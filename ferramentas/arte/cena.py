"""Cena do telecentro de Igará (fundo da tela inicial e das missões), em formas para o material.py.
Biblioteca de bairro à beira do rio: janela com palafitas e açaizeiros, mesa com o computador antigo,
estante de livros, quadro de recados, plantas. Sem personagens: o mascote entra por cima, no tapete."""
from bichos import P, T, E, K

PAREDE = "#e9e4cf"; TERRA = "#c8664a"; TERRA2 = "#a6492a"; SALVIA = "#8fb79a"; SALVIA2 = "#3f6b4c"
MADEIRA = "#a8774f"; MADEIRA2 = "#7a5236"; OCRE = "#e9b06a"; RIO = "#a9cfd3"; CREME = "#f6efdc"

def R(x, y, w, h, fill, sw=2.6, stroke=K, rx=3, vol=True):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    return {"svg": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{s}/>', "volume": vol}

def mover(formas, dx, dy, s=1):
    return [{"svg": f'<g transform="translate({dx} {dy}) scale({s})">{f["svg"]}</g>', "volume": f["volume"]} for f in formas]


def parede(w, h, rodape, chao):
    f = [R(-10, -10, w + 20, h + 20, PAREDE, None, rx=0, vol=False)]
    # textura de cal: pinceladas largas e claras
    for k in range(9):
        y = 40 + k * (rodape - 60) / 9
        f.append(T(f"M{-20} {y:.0f} C{w*.3:.0f} {y-14:.0f} {w*.6:.0f} {y+12:.0f} {w+20} {y-6:.0f}", "#f1ecd9", 26, .5))
    # lambri de tábuas terracota
    f.append(R(-10, rodape, w + 20, h - rodape + 10, TERRA, None, rx=0))
    f.append(R(-10, rodape - 10, w + 20, 16, TERRA2, 2.6, rx=2, vol=False))
    x = 30
    while x < w:
        f.append(T(f"M{x} {rodape + 10} V{chao}", TERRA2, 2.4, .8)); x += 64
    # assoalho de tábuas corridas, com as juntas abrindo um pouco para a frente
    f.append(R(-10, chao, w + 20, h - chao + 10, "#c99a68", 2.8, rx=0))
    f.append(R(-10, chao - 6, w + 20, 12, MADEIRA2, 2.4, rx=1, vol=False))
    n = 14
    for k in range(-2, n + 3):
        x0 = w * k / n; x1 = w / 2 + (x0 - w / 2) * 1.5
        f.append(T(f"M{x0:.0f} {chao + 6} L{x1:.0f} {h + 10}", "#a8774f", 2.2, .85))
    for k, yy in enumerate((.25, .55, .85)):
        y = chao + (h - chao) * yy
        for j in range(0, n, 2):
            xx = w * (j + (k % 2)) / n
            f.append(T(f"M{xx:.0f} {y:.0f} h{w/n*.9:.0f}", "#b3855a", 2, .5))
    return f


def janela(x, y, w, h):
    f = [R(x - 18, y - 18, w + 36, h + 36, MADEIRA2, 3, rx=8)]
    f.append(R(x, y, w, h, "#dfe9df", 2.6, rx=4, vol=False))
    # céu, sol, margem de lá, rio
    f.append(E(x + w * .78, y + h * .2, w * .07, w * .07, OCRE, K, 2.4))
    f.append(P(f"M{x} {y+h*.52} C{x+w*.25} {y+h*.46} {x+w*.6} {y+h*.5} {x+w} {y+h*.45} V{y+h*.62} H{x}Z", SALVIA, 2.4))
    f.append(P(f"M{x} {y+h*.6} C{x+w*.3} {y+h*.58} {x+w*.7} {y+h*.63} {x+w} {y+h*.59} V{y+h} H{x}Z", RIO, 2.4))
    for k in range(4):
        yy = y + h * (.68 + k * .08); xx = x + w * (.12 + (k % 2) * .4)
        f.append(T(f"M{xx:.0f} {yy:.0f} q{w*.05:.0f} -5 {w*.1:.0f} 0 q{w*.05:.0f} 5 {w*.1:.0f} 0", "#ecf4f2", 2.6))
    # açaizeiros: tronco fino e alto, folhas que caem como penas
    for ax, ah in ((.14, .42), (.22, .34), (.86, .40)):
        bx = x + w * ax; by = y + h * .55; ty = by - h * ah
        f.append(T(f"M{bx:.0f} {by:.0f} C{bx-4:.0f} {(by+ty)/2:.0f} {bx+3:.0f} {ty+20:.0f} {bx:.0f} {ty:.0f}", MADEIRA2, 4.5))
        for dx, dy in ((-46, 26), (-38, 40), (-20, 46), (22, 44), (40, 38), (48, 22), (0, -18)):
            f.append(T(f"M{bx:.0f} {ty:.0f} q{dx*.4:.0f} {-abs(dy)*.5+dy*.2:.0f} {dx:.0f} {dy:.0f}", SALVIA2, 3.4))
        f.append(E(bx + 4, ty + 12, 7, 5, "#5b3550", K, 1.6))  # cacho de açaí
    # palafita: casa de madeira sobre esteios, na beira
    px = x + w * .46; py = y + h * .56
    for k in range(4):
        f.append(R(px + k * 22, py, 6, h * .14, MADEIRA2, 1.8, rx=1, vol=False))
    f.append(R(px - 8, py - 50, 92, 52, "#c4956a", 2.4, rx=2))
    f.append(P(f"M{px-18} {py-48} L{px+38} {py-86} L{px+94} {py-48}Z", TERRA, 2.4))
    f.append(R(px + 6, py - 36, 18, 22, "#5b6f7a", 2, rx=1, vol=False))
    f.append(R(px + 50, py - 40, 18, 40, MADEIRA2, 2, rx=1, vol=False))
    # canoa
    f.append(P(f"M{x+w*.62:.0f} {y+h*.8:.0f} q{w*.1:.0f} 14 {w*.2:.0f} 0 q-{w*.1:.0f} 6 -{w*.2:.0f} 0Z", MADEIRA2, 2.2))
    # caixilho em cruz e peitoril
    f.append(R(x + w / 2 - 8, y, 16, h, MADEIRA2, 2.4, rx=2, vol=False))
    f.append(R(x, y + h * .5 - 7, w, 14, MADEIRA2, 2.4, rx=2, vol=False))
    f.append(R(x - 34, y + h + 14, w + 68, 22, MADEIRA, 2.8, rx=4))
    # vaso de manjericão no peitoril
    f += vaso(x + w * .16, y + h + 14, .8)
    return f


def vaso(x, y, s=1.0, alta=False):
    f = []
    if alta:  # costela-de-adão
        for dx, dy, r in ((-60, -150, -30), (40, -170, 25), (-10, -210, 0), (70, -110, 50), (-80, -90, -55)):
            f.append({"svg": f'<g transform="translate({x+dx*s} {y+dy*s}) rotate({r}) scale({s})"><path d="M0 40 C-40 30 -48 -10 -30 -34 C-14 -54 14 -54 30 -34 C48 -10 40 30 0 40Z" fill="{SALVIA}" stroke="{K}" stroke-width="2.6" stroke-linejoin="round"/><path d="M0 38 V-40 M0 10 L-22 -6 M0 -10 L20 -24 M0 20 L24 6" fill="none" stroke="{SALVIA2}" stroke-width="2.4" stroke-linecap="round"/></g>', "volume": True})
            f.append(T(f"M{x} {y-20*s} Q{x+dx*s*.5} {y+dy*s*.4} {x+dx*s} {y+dy*s+38*s}", SALVIA2, 3))
    else:
        for a in (-50, -25, 0, 25, 50):
            f.append({"svg": f'<g transform="translate({x} {y-28*s}) rotate({a}) scale({s})"><path d="M0 0 C-14 -20 -10 -46 0 -56 C10 -46 14 -20 0 0Z" fill="{SALVIA}" stroke="{K}" stroke-width="2.4" stroke-linejoin="round"/></g>', "volume": True})
    w = 38 * s if not alta else 64 * s
    hh = 40 * s if not alta else 70 * s
    f.append(P(f"M{x-w} {y-hh} H{x+w} L{x+w*.8} {y} H{x-w*.8}Z", TERRA, 2.6))
    f.append(R(x - w - 4 * s, y - hh - 6 * s, 2 * w + 8 * s, 12 * s, TERRA2, 2.4, rx=3, vol=False))
    return f


def mesa(x, y, s=1.0):
    """Mesa do telecentro com o computador antigo (monitor de tubo), teclado, mouse, caneca."""
    f = []
    f.append(R(x + 20 * s, y, 18 * s, 280 * s, MADEIRA2, 2.6, rx=3))
    f.append(R(x + 380 * s, y, 18 * s, 280 * s, MADEIRA2, 2.6, rx=3))
    f.append(R(x + 30 * s, y + 140 * s, 360 * s, 14 * s, MADEIRA2, 2.4, rx=3, vol=False))
    # gabinete no chão
    f.append(R(x + 270 * s, y + 150 * s, 80 * s, 130 * s, "#e3d8bf", 2.6, rx=6))
    f.append(T(f"M{x+290*s} {y+180*s} H{x+330*s} M{x+290*s} {y+196*s} H{x+330*s}", "#9c8f74", 2.4))
    f.append(E(x + 310 * s, y + 240 * s, 7 * s, 7 * s, SALVIA, K, 2))
    # tampo
    f.append(R(x - 10 * s, y - 22 * s, 440 * s, 30 * s, MADEIRA, 2.8, rx=5))
    # monitor de tubo bege
    f.append(P(f"M{x+110*s} {y-30*s} L{x+130*s} {y-56*s} H{x+250*s} L{x+270*s} {y-30*s}Z", "#d9cdb1", 2.6))
    f.append(R(x + 70 * s, y - 250 * s, 240 * s, 200 * s, "#e9dfc6", 2.8, rx=18))
    f.append(R(x + 92 * s, y - 230 * s, 196 * s, 146 * s, "#3f6b4c", 2.6, rx=10, vol=False))
    f.append(R(x + 100 * s, y - 222 * s, 180 * s, 130 * s, "#cfe2d4", 2, rx=8, vol=False))
    # na tela: a área de trabalho com três ícones de pasta
    for k in range(3):
        ix = x + (118 + k * 52) * s; iy = y - 200 * s
        f.append(P(f"M{ix} {iy} h{12*s} l{4*s} {5*s} h{18*s} v{24*s} h-{34*s}Z", OCRE, 1.8, vol=False))
    f.append(R(x + 100 * s, y - 104 * s, 180 * s, 12 * s, SALVIA2, None, rx=2, vol=False))
    f.append(E(x + 280 * s, y - 66 * s, 5 * s, 5 * s, OCRE, K, 1.6))
    # teclado e mouse
    f.append(P(f"M{x+60*s} {y-22*s} L{x+76*s} {y-40*s} H{x+284*s} L{x+300*s} {y-22*s}Z", "#e3d8bf", 2.4))
    for k in range(6):
        f.append(T(f"M{x+(92+k*34)*s} {y-31*s} h{20*s}", "#9c8f74", 3))
    f.append(E(x + 340 * s, y - 28 * s, 13 * s, 8 * s, "#e3d8bf", K, 2.2, vol=True))
    f.append(T(f"M{x+340*s} {y-36*s} C{x+344*s} {y-60*s} {x+320*s} {y-70*s} {x+300*s} {y-60*s}", K, 1.8))
    # caneca com lápis
    f.append(R(x + 372 * s, y - 70 * s, 38 * s, 48 * s, CREME, 2.4, rx=5))
    f.append(T(f"M{x+380*s} {y-70*s} L{x+372*s} {y-112*s} M{x+392*s} {y-70*s} L{x+398*s} {y-118*s}", TERRA, 5))
    f.append(T(f"M{x+402*s} {y-70*s} L{x+414*s} {y-104*s}", SALVIA2, 5))
    return f


def estante(x, y, w, h):
    f = [R(x, y, w, h, MADEIRA2, 3, rx=6)]
    f.append(R(x + 14, y + 14, w - 28, h - 28, "#8f6644", 2.4, rx=3, vol=False))
    cores = [TERRA, SALVIA, OCRE, CREME, SALVIA2, TERRA2, "#d8c7a4", SALVIA, OCRE, TERRA, CREME, "#5b6f7a"]
    prateleiras = 4
    ph = (h - 28) / prateleiras
    k = 0
    for p in range(prateleiras):
        py = y + 14 + (p + 1) * ph
        bx = x + 20
        while bx < x + w - 40:
            bw = 16 + (k * 7) % 14; bh = ph - 18 - (k * 11) % 22
            if k % 9 == 4:  # um livro deitado
                f.append(R(bx, py - 18, 54, 16, cores[k % len(cores)], 2.2, rx=2))
                bx += 60; k += 1; continue
            if k % 11 == 7:  # livro inclinado
                f.append({"svg": f'<rect x="{bx}" y="{py-bh}" width="{bw}" height="{bh}" rx="2" fill="{cores[k % len(cores)]}" stroke="{K}" stroke-width="2.2" transform="rotate(14 {bx} {py})"/>', "volume": True})
                bx += bw + 16; k += 1; continue
            f.append(R(bx, py - bh, bw, bh, cores[k % len(cores)], 2.2, rx=2))
            f.append(T(f"M{bx+3} {py-bh+12} h{bw-6}", "#5a3a26", 1.6, .5))
            bx += bw + 3; k += 1
        f.append(R(x + 10, py - 2, w - 20, 12, MADEIRA, 2.4, rx=2, vol=False))
    return f


def quadro(x, y, w, h):
    """Quadro de cortiça do telecentro com recados presos (sem letras: só riscos de texto)."""
    f = [R(x, y, w, h, MADEIRA2, 2.8, rx=5), R(x + 12, y + 12, w - 24, h - 24, "#d9b98c", 2, rx=2, vol=False)]
    papeis = [(.08, .1, .36, .38, CREME, -4), (.52, .08, .38, .34, "#f3d9a0", 5), (.12, .56, .32, .34, "#dbe8dc", 3), (.54, .5, .36, .4, CREME, -3)]
    for px, py, pw, ph, c, r in papeis:
        X = x + w * px; Y = y + h * py; Wd = w * pw; Hd = h * ph
        linhas = "".join(f'<path d="M{X+10:.0f} {Y+18+i*12:.0f} h{Wd-20-(i%2)*14:.0f}" fill="none" stroke="#8a6a50" stroke-width="2" stroke-linecap="round" opacity=".6"/>' for i in range(int((Hd - 20) / 12)))
        f.append({"svg": f'<g transform="rotate({r} {X+Wd/2:.0f} {Y+Hd/2:.0f})"><rect x="{X:.0f}" y="{Y:.0f}" width="{Wd:.0f}" height="{Hd:.0f}" fill="{c}" stroke="{K}" stroke-width="2"/>{linhas}<circle cx="{X+Wd/2:.0f}" cy="{Y+6:.0f}" r="5" fill="{TERRA}" stroke="{K}" stroke-width="1.6"/></g>', "volume": False})
    return f


def luminaria(x, y, comp):
    return [T(f"M{x} {y} V{y+comp}", K, 2.4),
            P(f"M{x-46} {y+comp+40} C{x-40} {y+comp} {x+40} {y+comp} {x+46} {y+comp+40}Z", SALVIA, 2.6),
            E(x, y + comp + 42, 14, 7, "#fbe7b4", K, 2)]


def tapete(cx, cy, rx, ry):
    return [E(cx, cy, rx, ry, SALVIA, K, 2.8, vol=True), E(cx, cy, rx * .8, ry * .7, "#a6c8ad", None, vol=False),
            {"svg": f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*.9:.0f}" ry="{ry*.84:.0f}" fill="none" stroke="#f3efe4" stroke-width="3" stroke-dasharray="10 12" opacity=".8"/>', "volume": False}]


def mesa_telecentro(x, y, s=1.0):
    """Mesa do telecentro com um monitor grande virado para quem olha: na tela, a caixa de e-mail aberta."""
    f = []
    f.append(R(x + 16 * s, y, 16 * s, 240 * s, MADEIRA2, 2.6, rx=3))
    f.append(R(x + 300 * s, y, 16 * s, 240 * s, MADEIRA2, 2.6, rx=3))
    f.append(R(x + 24 * s, y + 130 * s, 290 * s, 12 * s, MADEIRA2, 2.4, rx=3, vol=False))
    f.append(R(x - 14 * s, y - 22 * s, 380 * s, 30 * s, MADEIRA, 2.8, rx=5))
    # monitor grande no pé
    f.append(P(f"M{x+130*s} {y-22*s} L{x+142*s} {y-60*s} H{x+206*s} L{x+218*s} {y-22*s}Z", "#d9cdb1", 2.6))
    f.append(R(x + 10 * s, y - 290 * s, 330 * s, 236 * s, "#e9dfc6", 3, rx=14))
    f.append(R(x + 26 * s, y - 274 * s, 298 * s, 196 * s, "#fbfaf4", 2.4, rx=6, vol=False))
    # a janela do e-mail: barra sálvia, coluna de pastas, lista de mensagens, uma aberta com o envelope
    f.append(R(x + 26 * s, y - 274 * s, 298 * s, 26 * s, SALVIA, None, rx=4, vol=False))
    for k, c in enumerate((TERRA, OCRE, "#f3efe4")):
        f.append(E(x + (42 + k * 16) * s, y - 261 * s, 5 * s, 5 * s, c, K, 1.4))
    f.append(R(x + 26 * s, y - 248 * s, 70 * s, 170 * s, "#eef3ee", None, rx=0, vol=False))
    f.append(R(x + 34 * s, y - 238 * s, 54 * s, 20 * s, SALVIA2, 1.8, rx=4, vol=False))
    for k in range(4):
        f.append(T(f"M{x+38*s} {y-(200-k*24)*s} h{(40-k*6)*s}", "#8a7a64", 3))
    for k in range(4):
        yy = y - (236 - k * 36) * s
        f.append(R(x + 106 * s, yy, 208 * s, 28 * s, "#fff6dc" if k == 0 else "#fbfaf4", 1.6, rx=3, vol=False))
        f.append(E(x + 122 * s, yy + 14 * s, 7 * s, 7 * s, [TERRA, SALVIA, OCRE, "#5b6f7a"][k], None))
        f.append(T(f"M{x+138*s} {yy+10*s} h{(70-k*8)*s} M{x+138*s} {yy+19*s} h{(130-k*12)*s}", "#8a7a64", 2.6 if k == 0 else 2.2))
    f.append(R(x + 270 * s, y - 232 * s, 36 * s, 22 * s, "#fbfaf4", 2, rx=1, vol=False))
    f.append(T(f"M{x+270*s} {y-232*s} L{x+288*s} {y-219*s} L{x+306*s} {y-232*s}", K, 2))
    f.append(E(x + 175 * s, y - 66 * s, 5 * s, 5 * s, SALVIA, K, 1.6))
    # teclado e mouse
    f.append(P(f"M{x+70*s} {y-22*s} L{x+84*s} {y-38*s} H{x+260*s} L{x+274*s} {y-22*s}Z", "#e3d8bf", 2.4))
    for k in range(6):
        f.append(T(f"M{x+(98+k*28)*s} {y-30*s} h{16*s}", "#9c8f74", 3))
    f.append(E(x + 318 * s, y - 28 * s, 14 * s, 8 * s, "#e3d8bf", K, 2.2, vol=True))
    # caneca com lápis
    f.append(R(x - 4 * s, y - 70 * s, 34 * s, 48 * s, CREME, 2.4, rx=5))
    f.append(T(f"M{x+4*s} {y-70*s} L{x-4*s} {y-108*s} M{x+16*s} {y-70*s} L{x+22*s} {y-112*s}", TERRA, 5))
    return f


def tonho_aqui(dx, dy, s, mouse=None):
    """Seu Tonho sentado no banquinho, com a mão no mouse (bichos.tonho('tela')), posto na cena.
    mouse = posição do mouse na cena; a mão dele vai até lá."""
    import bichos
    mao = ((mouse[0] - dx) / s, (mouse[1] - dy) / s) if mouse else (-176, -222)
    f, _ = bichos.tonho("tela", mao=mao)
    out = []
    for p in f:
        g = dict(p); g["svg"] = f'<g transform="translate({dx} {dy}) scale({s})">{p["svg"]}</g>'; out.append(g)
    return out


def cena_computador():
    W, H = 1600, 1000
    f = parede(W, H, 560, 800)
    f += quadro(1150, 80, 250, 210)
    f += janela(640, 110, 400, 340)
    f += luminaria(360, -10, 130)
    f += estante(1210, 330, 330, 540)
    f += tapete(900, 920, 330, 60)
    f += mesa_telecentro(150, 700, 1.0)
    f += tonho_aqui(640, 930, .86, mouse=(150 + 318, 700 - 30))
    return f, (0, 0, W, H)


def cena_celular():
    W, H = 800, 1400
    f = parede(W, H, 860, 1120)
    f += janela(170, 140, 460, 400)
    f += quadro(40, 620, 220, 180)
    f += luminaria(730, -10, 110)
    f += mesa_telecentro(330, 1040, .82)
    f += tapete(290, 1310, 280, 56)
    f += tonho_aqui(680, 1350, .9, mouse=(330 + 318 * .82, 1040 - 30 * .82))
    return f, (0, 0, W, H)
