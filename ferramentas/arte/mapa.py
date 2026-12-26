"""Mapa da vila de Igará para a tela inicial do jogo, pintado em guache: a mesma geografia do mapa da ementa
(rio no meio, quatro partes, a trilha que passa pelos 12 lugares), sem nenhum texto (os nomes são HTML por cima)."""
import re
from pathlib import Path
from bichos import P, T, E, K

ARTE = Path(__file__).resolve().parents[2] / "conteudo" / "arte"

def pincel(d, cor, larg, cap="round", op=None):
    o = f' opacity="{op}"' if op else ""
    return {"svg": f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{larg}" stroke-linecap="{cap}" stroke-linejoin="round"{o}/>', "volume": False, "pincel": True}

def lugar(n, x, y, s):
    t = (ARTE / f"lugar-{n:02d}.svg").read_text()
    corpo = t[t.index(">") + 1:t.rindex("</svg>")]
    pecas = re.findall(r'<g\b[^>]*>.*?</g>|<[a-z]+\b[^>]*/>', corpo, re.S)
    tr = f"translate({x - 60 * s:.1f} {y - 96 * s:.1f}) scale({s})"
    out = []
    for p in pecas:
        vol = not ('opacity=".16"' in p or 'r="1.3"' in p)
        out.append({"svg": f'<g transform="{tr}">{p}</g>', "volume": vol})
    return out

def arvore(x, y, s):
    tr = f"translate({x} {y}) scale({s})"
    return [{"svg": f'<g transform="{tr}"><ellipse cx="0" cy="2" rx="22" ry="5" fill="#3a2a1c" opacity=".15"/></g>', "volume": False},
            {"svg": f'<g transform="{tr}"><path d="M0 0 V-26" fill="none" stroke="#7a5236" stroke-width="7" stroke-linecap="round"/></g>', "volume": False},
            {"svg": f'<g transform="{tr}"><path d="M-24 -28 C-32 -46 -14 -62 0 -58 C16 -62 32 -46 23 -28 C14 -18 -14 -18 -24 -28Z" fill="#8fb79a" stroke="#5a3a26" stroke-width="2.6" stroke-linejoin="round"/></g>', "volume": True},
            {"svg": f'<g transform="{tr}"><path d="M-10 -42 q5 -5 10 -4 M4 -34 q6 -4 9 -8" fill="none" stroke="#3f6b4c" stroke-width="2.4" stroke-linecap="round"/></g>', "volume": False}]

def capim(x, y):
    return T(f"M{x} {y} l-5 -13 M{x} {y} v-17 M{x} {y} l6 -12", "#3f6b4c", 3)

def ponte(x, y, rot, comp):
    f = []
    tr = f"translate({x} {y}) rotate({rot})"
    tabuas = "".join(f'<path d="M{-comp/2+8+k*11:.0f} -18 V18" stroke="#5a3a26" stroke-width="2" opacity=".6"/>' for k in range(int((comp - 12) / 11)))
    f.append({"svg": f'<g transform="{tr}"><rect x="{-comp/2}" y="-19" width="{comp}" height="38" rx="4" fill="#c4956a" stroke="#5a3a26" stroke-width="3"/>{tabuas}</g>', "volume": True})
    f.append({"svg": f'<g transform="{tr}"><path d="M{-comp/2-4} -19 H{comp/2+4} M{-comp/2-4} 19 H{comp/2+4}" stroke="#5a3a26" stroke-width="5" stroke-linecap="round"/></g>', "volume": False})
    return f

def vitoria(x, y, s=1):
    """Vitória-régia: folha redonda com o corte."""
    return {"svg": f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L13 -6 A15 8 0 1 0 14 4Z" fill="#8fb79a" stroke="#3f6b4c" stroke-width="2"/></g>', "volume": False}

def canoa(x, y, s=1):
    return [{"svg": f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -2 Q0 16 30 -2 Q0 4 -30 -2Z" fill="#7a5236" stroke="#5a3a26" stroke-width="2.2" stroke-linejoin="round"/></g>', "volume": True}]

def acai(x, y, s=1.0):
    """Açaizeiro: tronco fino e alto, folhas que caem como penas, cacho roxo."""
    f = [{"svg": f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="2" rx="16" ry="4" fill="#3a2a1c" opacity=".15"/></g>', "volume": False},
         {"svg": f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-3 -30 3 -60 0 -84" fill="none" stroke="#7a5236" stroke-width="4.5" stroke-linecap="round"/></g>', "volume": False}]
    folhas = "".join(f'<path d="M0 -84 q{dx*.45:.0f} {dy:.0f} {dx:.0f} {dy+18:.0f}" fill="none" stroke="#3f6b4c" stroke-width="3.4" stroke-linecap="round"/>' for dx, dy in ((-30, -14), (-24, -4), (-10, 2), (12, 0), (26, -6), (32, -16), (0, -26)))
    f.append({"svg": f'<g transform="translate({x} {y}) scale({s})">{folhas}</g>', "volume": False})
    f.append({"svg": f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="4" cy="-74" rx="5" ry="4" fill="#5b3550" stroke="#5a3a26" stroke-width="1.4"/></g>', "volume": False})
    return f

def fundo(w, h, faixas):
    f = [{"svg": f'<rect x="-10" y="-10" width="{w+20}" height="{h+20}" fill="#e6e6c8"/>', "volume": False}]
    for d, c in faixas:
        f.append({"svg": f'<path d="{d}" fill="{c}"/>', "volume": False})
    return f

# trilha e lugares (as mesmas coordenadas do mapa da ementa)
TRILHA = "M120 214 L120 419 L120 624 C120 694 322 694 322 624 L322 419 L322 214 C322 144 604 144 604 214 L604 419 L604 624 C604 694 820 694 820 624 L820 419 L820 214"
PONTOS = {1: (120, 214), 2: (120, 419), 3: (120, 624), 4: (322, 624), 5: (322, 419), 6: (322, 214),
          7: (604, 214), 8: (604, 419), 9: (604, 624), 10: (820, 624), 11: (820, 419), 12: (820, 214)}
RIO = "M470 -20 C446 120 512 230 474 380 C440 520 510 620 462 780"

def mapa_computador():
    W, H = 940, 760
    f = fundo(W, H, [("M-10 300 C200 250 420 320 640 280 C780 254 880 290 950 270 V770 H-10Z", "#dcdcb4"),
                     ("M-10 540 C220 500 440 570 660 530 C800 506 880 540 950 530 V770 H-10Z", "#d0d2a4")])
    # manchas de capim mais escuro, pinceladas largas
    for x, y in ((60, 120), (250, 330), (700, 300), (880, 140), (180, 720), (760, 720), (400, 520), (560, 90)):
        f.append(pincel(f"M{x-40} {y} q40 -10 80 0", "#c9cc98", 18, op=.7))
    f.append(pincel(RIO, "#7fb0b5", 70, "butt"))
    f.append(pincel(RIO, "#a9cfd3", 56, "butt"))
    f.append(T("M474 40 q-6 20 2 40 M486 300 q-8 30 0 60 M466 560 q8 30 -2 60", "#ecf4f2", 2.6))
    f += [vitoria(462, 300), vitoria(490, 480, .9), vitoria(470, 650), vitoria(452, 520, .7)]
    f += canoa(482, 400, 1.5)
    f.append(pincel(TRILHA, "#b87a55", 34, op=.8))
    f.append(pincel(TRILHA, "#e8c49a", 24))
    f.append(T(TRILHA, "#c9a27a", 2, .7))
    f += ponte(470, 161, -1, 104)
    for x, y, s in ((230, 330, 1.1), (712, 330, 1.1), (232, 520, .9), (706, 520, 1), (30, 330, .9), (900, 480, .9), (40, 120, .8), (900, 90, .8), (220, 120, .9), (720, 120, .8), (40, 520, .8), (900, 720, .9), (230, 730, .8), (700, 740, .8)):
        f += arvore(x, y, s)
    for x, y, s in ((410, 290, 1), (545, 270, .9), (406, 560, 1.1), (548, 690, 1), (396, 742, .8), (548, 450, .8)):
        f += acai(x, y, s)
    for x, y in ((215, 420), (720, 420), (40, 700), (215, 236), (930, 600), (380, 300), (560, 520)):
        f.append(capim(x, y))
    for n, (x, y) in PONTOS.items():
        f += lugar(n, x, y + 22, .9)
    return f, (0, 0, W, H), PONTOS

TRILHA_C = "M68 138 L195 138 L322 138 L322 344 L195 344 L68 344 L68 618 L195 618 L322 618 L322 828 L195 828 L68 828"
PONTOS_C = {1: (68, 138), 2: (195, 138), 3: (322, 138), 4: (322, 344), 5: (195, 344), 6: (68, 344),
            7: (68, 618), 8: (195, 618), 9: (322, 618), 10: (322, 828), 11: (195, 828), 12: (68, 828)}
RIO_C = "M-20 476 C80 454 170 500 250 478 C320 460 360 488 410 472"

def mapa_celular():
    W, H = 390, 912
    f = fundo(W, H, [("M-10 200 C120 176 240 226 400 196 V922 H-10Z", "#dcdcb4"),
                     ("M-10 660 C120 636 240 686 400 656 V922 H-10Z", "#d0d2a4")])
    f.append(pincel(RIO_C, "#7fb0b5", 66, "butt"))
    f.append(pincel(RIO_C, "#a9cfd3", 54, "butt"))
    f += [vitoria(180, 486), vitoria(300, 470), vitoria(250, 490, .7)]
    f += canoa(130, 482, 1.2)
    f.append(pincel(TRILHA_C, "#b87a55", 30, op=.8))
    f.append(pincel(TRILHA_C, "#e8c49a", 22))
    f += ponte(68, 476, 90, 92)
    for x, y, s in ((258, 250, .6), (128, 250, .6), (30, 250, .6), (258, 730, .6), (128, 730, .6), (360, 900, .6), (30, 40, .6), (360, 40, .6), (200, 40, .5)):
        f += arvore(x, y, s)
    for x, y, s in ((250, 434, .7), (350, 530, .7), (24, 540, .6), (380, 440, .6)):
        f += acai(x, y, s)
    for x, y in ((20, 236), (376, 560), (20, 716), (140, 896), (260, 896), (300, 40)):
        f.append(capim(x, y))
    for n, (x, y) in PONTOS_C.items():
        f += lugar(n, x, y + 18, .78)
    return f, (0, 0, W, H), PONTOS_C
