"""Material da arte do Capybara.digital: guache e lápis de cor sobre papel.

Cada desenho é uma lista de formas SVG simples (como na ementa). Este módulo pinta essas formas como se fossem
feitas à mão:
- papel com fibra e dente (o lápis só pega nos picos do papel);
- guache opaco: borda da mancha levemente irregular e mais escura (o pigmento acumula na borda), pinceladas
  que variam o tom dentro da mancha, um pouco de luz (guache com branco) no lado de cima;
- lápis de cor: hachura diagonal nas sombras de cada peça, falhando onde o papel é fundo;
- contorno de lápis marrom (#5a3a26), tremido e granulado, nunca uma linha de computador.

Uso: pintar(formas, viewbox, largura, fundo=None) -> PIL.Image RGBA. Uma "forma" é um dict:
  {"svg": '<path d=... fill=... stroke=...>', "volume": True/False}
As formas com preenchimento viram guache (e ganham sombra e luz se volume=True); os traços viram lápis.
"""
import io, re
import numpy as np
from PIL import Image, ImageFilter
import cairosvg

CONTORNO = (0x5a, 0x3a, 0x26)
PAPEL = (0xf3, 0xef, 0xe4)
SOMBRA_LAPIS = (0x6b, 0x3f, 0x2a)   # lápis terra de siena queimada para hachura

_rng = np.random.default_rng(31)


# ---------------------------------------------------------------- ruídos
def ruido(h, w, escala, seed=None, aniso=1.0):
    """Ruído suave em [0,1]. escala = tamanho do grão em px; aniso > 1 estica na horizontal (pincelada)."""
    r = np.random.default_rng(seed) if seed is not None else _rng
    sh, sw = max(2, int(h / escala) + 2), max(2, int(w / (escala * aniso)) + 2)
    base = (r.random((sh, sw)) * 255).astype(np.uint8)
    im = Image.fromarray(base, "L").resize((w, h), Image.BICUBIC)
    a = np.asarray(im, dtype=np.float32) / 255.0
    return a


def fractal(h, w, escala, oitavas=3, seed=0, aniso=1.0):
    t = np.zeros((h, w), np.float32); amp = 1.0; s = 0.0
    for k in range(oitavas):
        t += amp * ruido(h, w, max(1.0, escala / (2 ** k)), seed + k, aniso); s += amp; amp *= 0.5
    return t / s


def borrar(a, raio):
    if raio <= 0:
        return a
    im = Image.fromarray(np.clip(a * 255 + 0.5, 0, 255).astype(np.uint8), "L")
    return np.asarray(im.filter(ImageFilter.GaussianBlur(raio)), dtype=np.float32) / 255.0


def deslocar_campo(h, w, escala, amp, seed):
    dx = (fractal(h, w, escala, 2, seed) - 0.5) * 2 * amp
    dy = (fractal(h, w, escala, 2, seed + 50) - 0.5) * 2 * amp
    return dx, dy


def amostrar(a, dx, dy):
    """Amostragem bilinear de a (h,w[,c]) em (y+dy, x+dx)."""
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    x = np.clip(xx + dx, 0, w - 1.001); y = np.clip(yy + dy, 0, h - 1.001)
    x0 = x.astype(np.int32); y0 = y.astype(np.int32); fx = x - x0; fy = y - y0
    if a.ndim == 3:
        fx = fx[..., None]; fy = fy[..., None]
    p = a[y0, x0] * (1 - fx) * (1 - fy) + a[y0, x0 + 1] * fx * (1 - fy) + a[y0 + 1, x0] * (1 - fx) * fy + a[y0 + 1, x0 + 1] * fx * fy
    return p


def mover(a, dx, dy):
    """Translada a máscara inteira (inteiros), preenchendo com 0."""
    out = np.zeros_like(a)
    h, w = a.shape
    ys, yd = (slice(0, h - dy), slice(dy, h)) if dy >= 0 else (slice(-dy, h), slice(0, h + dy))
    xs, xd = (slice(0, w - dx), slice(dx, w)) if dx >= 0 else (slice(-dx, w), slice(0, w + dx))
    out[yd, xd] = a[ys, xs]
    return out


# ---------------------------------------------------------------- papel
def dente_do_papel(h, w, seed=7):
    """Mapa do relevo do papel: grão fino + fibras compridas em várias direções. 1 = pico (o lápis pega)."""
    grao = ruido(h, w, 1.3, seed)
    grao2 = ruido(h, w, 2.6, seed + 1)
    fibras = 0.5 * ruido(h, w, 3.0, seed + 2, aniso=7) + 0.5 * ruido(h, w, 3.0, seed + 3, aniso=1 / 6)
    t = 0.45 * grao + 0.3 * grao2 + 0.25 * fibras
    t = (t - t.mean()) / (t.std() + 1e-6)
    return np.clip(0.5 + 0.22 * t, 0, 1)


def papel(h, w, cor=PAPEL, seed=7):
    t = dente_do_papel(h, w, seed)
    manchas = fractal(h, w, max(h, w) / 6, 3, seed + 9)
    base = np.array(cor, np.float32)[None, None, :] / 255.0
    luz = 1 + (t - 0.5) * 0.06 + (manchas - 0.5) * 0.035
    return np.clip(base * luz[..., None], 0, 1), t


# ---------------------------------------------------------------- SVG
def _svg(conteudo, viewbox, w, h):
    vb = " ".join(str(v) for v in viewbox)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" '
            f'preserveAspectRatio="none">{conteudo}</svg>')


def rasterizar(conteudo, viewbox, w, h):
    png = cairosvg.svg2png(bytestring=_svg(conteudo, viewbox, w, h).encode(), output_width=w, output_height=h)
    a = np.asarray(Image.open(io.BytesIO(png)).convert("RGBA"), dtype=np.float32) / 255.0
    return a


_ATTR_STROKE = re.compile(r'\s(stroke|stroke-width|stroke-linejoin|stroke-linecap|stroke-dasharray)="[^"]*"')
_FILL = re.compile(r'\sfill="([^"]*)"')


def so_preenchimento(el):
    """A forma sem o contorno (o contorno vira lápis à parte)."""
    m = _FILL.search(el)
    if m and m.group(1) == "none":
        return None
    if not m and re.match(r"\s*<(path|line|polyline)", el) and 'stroke=' in el:
        return None
    return _ATTR_STROKE.sub("", el)


def so_traco(el):
    if 'stroke=' not in el:
        return None
    if re.search(r'stroke="none"', el):
        return None
    t = _FILL.sub(' fill="none"', el)
    if not _FILL.search(t):
        t = t.replace("<path", '<path fill="none"', 1).replace("<rect", '<rect fill="none"', 1).replace("<circle", '<circle fill="none"', 1).replace("<ellipse", '<ellipse fill="none"', 1)
    return t


# ---------------------------------------------------------------- pintura
def _faixas(H, W, escala, angulo, seed):
    """Campo de pinceladas compridas numa direção qualquer (ruído esticado e girado)."""
    n = int(max(H, W) * 1.5)
    a = fractal(n, n, escala, 2, seed, aniso=6)
    im = Image.fromarray((a * 255).astype(np.uint8), "L").rotate(angulo, resample=Image.BILINEAR)
    y0 = (n - H) // 2; x0 = (n - W) // 2
    return np.asarray(im, dtype=np.float32)[y0:y0 + H, x0:x0 + W] / 255.0


def pintar(formas, viewbox, largura, fundo=None, luz=(-1, -1.3), seed=3, escala_traco=1.0, hachura=True, textura=0.0):
    """Pinta as formas no material. viewbox = (x, y, w, h). Devolve PIL RGBA (fundo transparente se fundo=None).
    fundo: cor RGB do papel, para cenas que cobrem a imagem inteira."""
    vx, vy, vw, vh = viewbox
    W = int(largura); H = int(round(largura * vh / vw))
    k = W / vw  # px por unidade
    tinta, dente = papel(H, W, fundo or PAPEL, seed)
    alfa_total = np.zeros((H, W), np.float32) if fundo is None else np.ones((H, W), np.float32)
    cor = tinta.copy()
    sombra_total = np.zeros((H, W), np.float32)
    lado = max(2, int(round(min(W, H) * 0.012)))
    lx, ly = luz
    nrm = (lx * lx + ly * ly) ** 0.5; lx /= nrm; ly /= nrm
    # campo de tremor da borda do guache (o mesmo para tudo: o papel é um só)
    gdx, gdy = deslocar_campo(H, W, max(6, W / 90), max(0.8, W / 900) * (1 + 1.6 * textura), seed + 11)
    if textura:
        # guache feito à mão: densidade desigual (manchas largas), pinceladas compridas em três direções,
        # pincel seco que falha na borda deixando o papel aparecer
        manchas_g = fractal(H, W, max(20, W / 7), 3, seed + 61)
        faixas = [_faixas(H, W, max(4, W / esc), ang, seed + 71 + k) for k, (ang, esc) in enumerate(((28, 40), (-35, 70), (80, 55)))]
        seco = fractal(H, W, max(2, W / 260), 2, seed + 81)
    pinc = fractal(H, W, max(4, W / 70), 3, seed + 21, aniso=3.5)
    pinc2 = fractal(H, W, max(4, W / 60), 3, seed + 23, aniso=1 / 3)
    tdx, tdy = deslocar_campo(H, W, max(5, W / 120), max(0.7, W / 700) * escala_traco, seed + 41)
    pressao = 0.75 + 0.25 * fractal(H, W, max(8, W / 40), 2, seed + 43)
    grao = np.clip(0.75 + (dente - 0.5) * 1.4, 0.45, 1)
    quebra = np.clip((fractal(H, W, max(6, W / 45), 2, seed + 91) - 0.28) * 3.2, 0.12, 1) if textura else None
    for i, f in enumerate(formas):
        el = f["svg"] if isinstance(f, dict) else f
        vol = f.get("volume", True) if isinstance(f, dict) else True
        pincel = isinstance(f, dict) and f.get("pincel")
        if isinstance(f, dict) and f.get("lapis"):
            # traço de lápis já pronto (pelos, hachuras desenhadas): vai direto para o lápis, com recorte se houver
            cor, alfa_total = _lapis(el, cor, alfa_total, viewbox, W, H, tdx, tdy, pressao if quebra is None else pressao * quebra, grao, bruto=True)
            continue
        pf = el if pincel else so_preenchimento(el)
        if not pf:
            cor, alfa_total = _lapis(el, cor, alfa_total, viewbox, W, H, tdx, tdy, pressao if quebra is None else pressao * quebra, grao)
            continue
        r = rasterizar(pf, viewbox, W, H)
        cx = _caixa(r[..., 3], H, W, lado * 6 + 8)
        if cx is None:
            cor, alfa_total = _lapis(el, cor, alfa_total, viewbox, W, H, tdx, tdy, pressao if quebra is None else pressao * quebra, grao)
            continue
        Y = slice(cx[0], cx[1]); X = slice(cx[2], cx[3])
        a = amostrar(r[Y, X, 3], gdx[Y, X], gdy[Y, X])
        rgb = amostrar(r[Y, X, :3], gdx[Y, X], gdy[Y, X])  # o PNG do cairo já vem com alfa reto
        area = a.sum() / (W * H)
        # pincelada: o tom varia dentro da mancha, em faixas
        direcao = (pinc if (i % 2 == 0) else pinc2)[Y, X]
        rgb = rgb * (1 + (direcao[..., None] - 0.5) * 0.10)
        if textura and area > 0.0015:
            fx = faixas[i % 3][Y, X]
            rgb = rgb * (1 + ((fx - 0.5) * 0.2 + (manchas_g[Y, X] - 0.5) * 0.24)[..., None] * textura)
            # pincel seco na borda: onde o dente do papel é fundo, a tinta não pega
            r_b = max(2.0, W / 220)
            faixa_borda = np.clip((a - borrar(a, r_b)) * 2.2, 0, 1)
            falha = np.clip((0.42 - dente[Y, X] * 0.55 - seco[Y, X] * 0.35) * 9, 0, 1)
            a = a * (1 - faixa_borda * falha * 0.9 * textura)
        # pigmento acumula na borda (só manchas que não são minúsculas)
        if area > 0.0004:
            borda = np.clip(a - borrar(a, max(1.5, W / 500)), 0, 1)
            rgb = rgb * (1 - 0.28 * borda[..., None])
        # volume: sombra no lado oposto à luz, luz do lado de cima
        if vol and area > 0.0006:
            d = max(2, int(round(np.sqrt(area) * min(W, H) * 0.18)))
            d = min(max(d, lado), lado * 5)
            fora_sombra = mover(a, int(round(lx * d)), int(round(ly * d)))  # a forma empurrada para a luz
            sm = np.clip(a - fora_sombra, 0, 1)
            sm = borrar(sm, d * 0.6) * a
            fora_luz = mover(a, int(round(-lx * d * 0.7)), int(round(-ly * d * 0.7)))
            lz = borrar(np.clip(a - fora_luz, 0, 1), d * 0.6) * a
            rgb = rgb * (1 - 0.24 * sm[..., None]) + (1 - rgb) * 0.2 * lz[..., None]
            sombra_vis = sm
        else:
            sombra_vis = np.zeros_like(a)
        # guache opaco: cobre o que está embaixo (inclusive sombras já hachuradas)
        cor[Y, X] = cor[Y, X] * (1 - a[..., None]) + np.clip(rgb, 0, 1) * a[..., None]
        sombra_total[Y, X] = sombra_total[Y, X] * (1 - a) + sombra_vis
        alfa_total[Y, X] = alfa_total[Y, X] + a * (1 - alfa_total[Y, X])
        if pincel:
            continue
        cor, alfa_total = _lapis(el, cor, alfa_total, viewbox, W, H, tdx, tdy, pressao if quebra is None else pressao * quebra, grao)
    # granulação do guache no dente do papel
    cor = cor * (1 + (dente[..., None] - 0.5) * 0.07)
    # hachura de lápis de cor nas sombras
    if hachura:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        passo = max(3.0, W / 260) * escala_traco
        jit = (fractal(H, W, passo * 3, 2, seed + 31) - 0.5) * passo * 0.8
        fase = ((xx + yy * 0.9) + jit) / passo
        linha = np.clip(1 - np.abs(fase - np.round(fase)) * 2.6, 0, 1)
        pega = np.clip((dente - 0.38) * 3.2, 0, 1)
        h_mask = np.clip(sombra_total * 1.6, 0, 1) * alfa_total
        forca = linha * pega * h_mask * 0.75
        lap = np.array(SOMBRA_LAPIS, np.float32)[None, None, :] / 255.0
        cor = cor * (1 - forca[..., None]) + cor * lap * forca[..., None] * 1.0
    out = np.dstack([np.clip(cor, 0, 1), np.clip(alfa_total, 0, 1)])
    return Image.fromarray((out * 255).astype(np.uint8), "RGBA")


def _lapis(el, cor, alfa_total, viewbox, W, H, tdx, tdy, pressao, grao, bruto=False):
    """Contorno de lápis de uma forma, logo depois do guache dela (o que fica atrás some atrás)."""
    t = el if bruto else so_traco(el)
    if not t:
        return cor, alfa_total
    r = rasterizar(t, viewbox, W, H)
    cx = _caixa(r[..., 3], H, W, 12)
    if cx is None:
        return cor, alfa_total
    Y = slice(cx[0], cx[1]); X = slice(cx[2], cx[3])
    a = amostrar(r[Y, X, 3], tdx[Y, X], tdy[Y, X])
    rgb = amostrar(r[Y, X, :3], tdx[Y, X], tdy[Y, X])
    a = np.clip(a * pressao[Y, X] * grao[Y, X] * 1.35, 0, 1)
    cor[Y, X] = cor[Y, X] * (1 - a[..., None]) + rgb * a[..., None]
    alfa_total[Y, X] = np.maximum(alfa_total[Y, X], a)
    return cor, alfa_total


def _caixa(al, H, W, pad):
    ys = np.where(al.max(axis=1) > 0.01)[0]
    if len(ys) == 0:
        return None
    xs = np.where(al.max(axis=0) > 0.01)[0]
    return (max(0, ys[0] - pad), min(H, ys[-1] + pad + 1), max(0, xs[0] - pad), min(W, xs[-1] + pad + 1))


def salvar_webp(im, caminho, w=None, q=88):
    if w and im.width != w:
        im = im.resize((w, int(round(im.height * w / im.width))), Image.LANCZOS)
    im.save(caminho, "WEBP", quality=q, method=6)
    return im
