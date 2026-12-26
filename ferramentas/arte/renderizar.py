"""Gera toda a arte do jogo em img/ (guache e lápis de cor sobre papel, ver material.py).
Uso: python3 ferramentas/arte/renderizar.py [cena|bichos|mapa|icones|retratos|grao|objetos|lugares|extras] (sem argumento: tudo)."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from material import pintar, salvar_webp
import bichos, cena, mapa, icones, objetos

RAIZ = Path(__file__).resolve().parents[2]
IMG = RAIZ / "img"
FUNDO_SALA = (0xe9, 0xe4, 0xcf)
# px por unidade na saída: igual para os três bichos, para o traço ter a mesma espessura em todos
ESCALA = 1.5
SUPER = 1.6  # pinta maior e reduz: o lápis fica fino e nítido


def bicho(fn, pose, nome):
    f, vb = fn(pose)
    w_final = int(round(vb[2] * ESCALA))
    im = pintar(f, vb, int(w_final * SUPER), textura=1.0)
    return salvar_webp(im, IMG / f"{nome}.webp", w_final)


def fazer_bichos():
    out = {}
    for fn, nome, poses in ((bichos.capybara, "capybara", ("corpo", "feliz", "pensa")), (bichos.tonho, "tonho", ("corpo", "feliz")), (bichos.jaci, "jaci", ("corpo", "feliz"))):
        for p in poses:
            im = bicho(fn, p, f"{nome}-{p}")
            out[f"{nome}-{p}"] = im.size
            print(f"{nome}-{p}.webp", im.size)
    return out


def fazer_cabeca():
    f, vb = bichos.capybara_cabeca()
    im = pintar(f, vb, 512, escala_traco=1.2, textura=1.0)
    salvar_webp(im, IMG / "capybara-cabeca.webp", 256)
    print("capybara-cabeca.webp")


def fazer_retratos():
    for nome, fn in (("capybara", bichos.capybara), ("tonho", bichos.tonho), ("jaci", bichos.jaci)):
        f, vb_corpo = fn("retrato" if nome == "jaci" else "corpo")
        vb = bichos.retrato_de(nome) or vb_corpo
        # fundo do retrato: papel sálvia claro dentro do círculo
        fundo = [{"svg": f'<rect x="{vb[0]-20}" y="{vb[1]-20}" width="{vb[2]+40}" height="{vb[3]+40}" fill="#dfe8dc"/>', "volume": False}]
        im = pintar(fundo + f, vb, 512, fundo=(0xdf, 0xe8, 0xdc), escala_traco=1.3, textura=0.8)
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).ellipse((6, 6, im.width - 6, im.height - 6), fill=255)
        im.putalpha(m)
        d = ImageDraw.Draw(im)
        d.ellipse((6, 6, im.width - 6, im.height - 6), outline=(0x5a, 0x3a, 0x26, 255), width=7)
        salvar_webp(im, IMG / f"retrato-{nome}.webp", 256)
        print(f"retrato-{nome}.webp")


def fazer_cena():
    f, vb = cena.cena_computador()
    salvar_webp(pintar(f, vb, 1600, fundo=FUNDO_SALA, textura=.6).convert("RGB"), IMG / "cena-fundo.webp", q=84)
    f, vb = cena.cena_celular()
    salvar_webp(pintar(f, vb, 800, fundo=FUNDO_SALA, textura=.6).convert("RGB"), IMG / "cena-fundo-cel.webp", q=84)
    print("cena-fundo.webp, cena-fundo-cel.webp")


def fazer_mapa():
    pos = {}
    for nome, fn, w in (("mapa-vila", mapa.mapa_computador, 1600), ("mapa-vila-cel", mapa.mapa_celular, 800)):
        f, vb, pontos = fn()
        salvar_webp(pintar(f, vb, w, fundo=(0xe6, 0xe6, 0xc8), escala_traco=1.15, textura=.45).convert("RGB"), IMG / f"{nome}.webp", q=84)
        pos[nome] = {"proporcao": f"{vb[2]}/{vb[3]}",
                     "lugares": {str(n): [round(x / vb[2] * 100, 2), round(y / vb[3] * 100, 2)] for n, (x, y) in pontos.items()}}
        print(f"{nome}.webp")
    pos["nota"] = "x, y em % da imagem: o ponto da trilha de cada lugar (o desenho fica logo acima; o rótulo vai logo abaixo)."
    (Path(__file__).resolve().parent / "posicoes.json").write_text(json.dumps(pos, ensure_ascii=False, indent=1))



def fazer_grao():
    """Grão do papel para a interface (img/grao.webp): textura sem cor, com transparência, que emenda nas bordas.
    O CSS põe por cima da cor de cada folha, botão ou painel, e todo o jogo fica no mesmo papel da arte."""
    import numpy as np
    from PIL import Image
    n = 384
    import material as M
    A = M.dente_do_papel(n, n, seed=21)
    # emenda: no meio fica o original; nas bordas, a cópia deslocada meia volta (que emenda consigo mesma ao repetir)
    w1 = np.sin(np.linspace(0, np.pi, n)) ** 2
    w = np.minimum(w1[:, None], w1[None, :])
    g = A * w + np.roll(np.roll(A, n // 2, 0), n // 2, 1) * (1 - w)
    g = (g - g.mean()) / (g.std() + 1e-6)
    escuro = np.clip(-g, 0, None)
    rgba = np.zeros((n, n, 4), np.uint8)
    # vales escurecem (marrom do contorno), picos clareiam (branco): dois canais num só arquivo não dá, então fica o escuro
    rgba[..., :3] = (90, 58, 38)
    rgba[..., 3] = np.clip(escuro * 17 + 2, 0, 42).astype(np.uint8)
    Image.fromarray(rgba, 'RGBA').save(RAIZ / 'img' / 'grao.webp', 'WEBP', quality=80, method=6)

def fazer_icones():
    import predios
    for n, fn in predios.PREDIOS.items():
        im = pintar(fn(), predios.VIEWBOX_ICONE, 320, escala_traco=1.1, textura=.2)
        salvar_webp(im, IMG / f"mundo-{n:02d}.webp", 160)
    print("mundo-01..12.webp")


def fazer_lugares():
    import lugares
    for n, fn in lugares.LUGARES.items():
        im = pintar(fn(), lugares.RECORTE, 1200, fundo=FUNDO_SALA, escala_traco=1.3, textura=1.0).convert("RGB")
        salvar_webp(im, IMG / f"lugar-{n:02d}.webp", q=82)
    print("lugar-01..12.webp")


def fazer_objetos():
    for nome, fn in objetos.OBJETOS.items():
        im = pintar(fn(), objetos.VB, 640, escala_traco=1.1, textura=.7)
        salvar_webp(im, IMG / f"obj-{nome}.webp", 320)
    im = pintar(objetos.prateleira(), (0, 0, 1600, 90), 1600, textura=.7)
    salvar_webp(im, IMG / "prateleira.webp")
    print("obj-*.webp, prateleira.webp")
    im = pintar(objetos.caderneta(), (0, 0, 560, 360), 1120, escala_traco=1.1, textura=.7)
    salvar_webp(im, IMG / "caderneta.webp", 560)
    im = pintar(objetos.selo_dia(), (-40, -40, 80, 80), 256, textura=.6)
    salvar_webp(im, IMG / "selo-dia.webp", 64)
    for nome, fn in objetos.ICONES.items():
        im = pintar(fn(), (-50, -50, 100, 100), 384, escala_traco=1.0, textura=.4)
        salvar_webp(im, IMG / f"ic-{nome}.webp", 96)
    print("caderneta.webp, selo-dia.webp, ic-*.webp")


def fazer_extras():
    import extras
    salvar_webp(pintar(extras.sem_saida(), extras.SEM_SAIDA_VB, 1600, fundo=FUNDO_SALA, escala_traco=1.25, textura=1.0).convert("RGB"),
                IMG / "sem-saida.webp", 1200, q=84)
    salvar_webp(pintar(extras.certificado(), extras.CERT_VB, 1400, escala_traco=1.3, textura=.5), IMG / "certificado-papel.webp", 1400, q=86)
    salvar_webp(pintar(extras.selo_cera(), extras.SELO_VB, 480, escala_traco=1.0, textura=.6), IMG / "selo-cera.webp", 240)
    salvar_webp(pintar(extras.caderneta_pagina(), extras.CAD_VB, 1200, escala_traco=1.3, textura=.35), IMG / "caderneta-pagina.webp", 1200, q=86)
    print("sem-saida.webp, certificado-papel.webp, selo-cera.webp, caderneta-pagina.webp")


if __name__ == "__main__":
    o = set(sys.argv[1:]) or {"cena", "bichos", "mapa", "icones", "retratos", "grao", "objetos"}
    if "bichos" in o: fazer_bichos()
    if "retratos" in o: fazer_retratos()
    if "cabeca" in o or "bichos" in o: fazer_cabeca()
    if "icones" in o: fazer_icones()
    if "cena" in o: fazer_cena()
    if "mapa" in o: fazer_mapa()
    if "grao" in o: fazer_grao()
    if "objetos" in o: fazer_objetos()
    if "lugares" in o: fazer_lugares()
    if "extras" in o: fazer_extras()
