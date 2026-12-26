"""Peças avulsas do jogo (crítico do jogo montado, r1): a estrada sem saída da 404, a folha do certificado,
o selo de cera e a página dupla da caderneta de conquistas. Mesmo guache e lápis; sem texto nas pinturas."""
import math
from bichos import P, T, E, K, Gl
from cena import R
import bichos
import predios as PR
import lugares as L

TE, TE2, SA, SA2, OC, OC2, CR, MA, MA2, VI = "#c8664a", "#a6492a", "#8fb79a", "#3f6b4c", "#e9b06a", "#c98a3e", "#f6efdc", "#a8774f", "#7a5236", "#b4c9c4"
G = L.G


def _estrela(cx, cy, r, ri=.42, rot=0):
    return " ".join(f"{'M' if i == 0 else 'L'}{cx + (r if i % 2 == 0 else r * ri) * math.sin(i * math.pi / 5 + rot):.1f} "
                    f"{cy - (r if i % 2 == 0 else r * ri) * math.cos(i * math.pi / 5 + rot):.1f}" for i in range(10)) + "Z"


# ------------------------------------------------------------------ 404: a estrada de terra que acaba na cerca
SEM_SAIDA_VB = (0, 0, 1200, 600)

def sem_saida():
    W, H = 1200, 600
    f = [R(-10, -10, W + 20, H + 20, "#e3ece6", None, rx=0, vol=False)]
    for k in range(5):
        y = 30 + k * 50
        f.append(T(f"M-20 {y} C300 {y-16} 700 {y+14} 1220 {y-8}", "#f2f6f1", 22, .45))
    f += PR.nuvem(180, 80, 2.6, "#f7f9f5") + PR.nuvem(560, 50, 1.8, "#f7f9f5")
    # morros e a vila ao fundo, à direita (casinhas pequenas, a torre da igrejinha)
    f += [P("M-20 330 C200 270 420 300 600 290 C800 280 1000 250 1220 280 V620 H-20Z", "#c9dcc4", 2.4)]
    f += [P("M-20 360 C260 330 520 350 760 336 C940 326 1080 320 1220 330 V620 H-20Z", "#b5cfb0", 2.4)]
    casas = L.casario(0, alt=(46, 38, 54, 42, 50, 36), larg=56)
    f += Gl([c for c in casas], "translate(700 300) scale(1)")[:6 * 4]
    f += [R(1040, 222, 30, 78, CR, 2.4, rx=2), P("M1034 222 L1055 186 L1076 222Z", TE, 2.4), R(1049, 196, 12, 14, VI, 1.8, rx=1, vol=False),
          T("M1055 186 V172 M1049 178 H1061", MA2, 2.4)]
    f += L.arvore(660, 316, .45) + L.arvore(1150, 312, .5)
    # campo do primeiro plano
    f += [P("M-20 400 C300 380 700 392 1220 376 V620 H-20Z", "#a8c79f", 2.4)]
    f += [T(" ".join(f"M{x} {430 + (x * 7) % 60} l-4 -12 M{x + 6} {432 + (x * 7) % 60} l3 -13" for x in range(20, 1200, 46)), SA2, 2, .5)]
    # a estrada de terra: sai da vila (direita, ao fundo), desce em curva e acaba na cerca, à esquerda
    f += [P("M900 300 C880 330 820 350 720 380 C560 420 400 430 240 446 C150 452 120 470 130 494 C150 512 200 516 260 518 C420 520 620 540 760 600 L1060 600 "
            "C960 540 900 470 900 420 C900 380 930 340 940 300Z", "#e3cfa6", 2.6)]
    f += [T("M905 320 C870 360 760 392 600 420 M640 470 C760 480 860 520 920 600", "#cdb48a", 3, .7)]
    f += [E(x, y, r, r * .6, "#cdb48a", K, 1.4) for x, y, r in ((520, 470, 7), (700, 500, 5), (810, 560, 8), (430, 455, 4), (880, 450, 5))]
    # a cerca de madeira atravessada na estrada e a placa sem nada escrito pregada nela
    for k, x in enumerate((150, 210, 270, 330, 390)):
        h = 96 + (k % 2) * 8
        f += [P(f"M{x - 8} {500} V{500 - h + 8} L{x} {500 - h} L{x + 8} {500 - h + 8} V{500}Z", MA, 2.4)]
    f += [R(130, 420, 290, 14, "#bf9265", 2.4, rx=2), R(130, 456, 290, 14, "#bf9265", 2.4, rx=2)]
    f += [T("M150 470 L390 424", MA2, 6), T("M150 470 L390 424", K, 1.6, .6)]   # a trave em diagonal
    f += [T("M268 404 V380", MA2, 3), R(222, 340, 110, 62, "#efe2c6", 2.8, rx=4), R(232, 350, 90, 42, "#f6efdc", 1.6, rx=2, vol=False),
          E(236, 352, 2.6, 2.6, K), E(318, 352, 2.6, 2.6, K)]
    f += [E(272, 506, 150, 12, "#3a2a1c", op=.14)]
    f += [P("M110 500 C120 470 140 470 150 500Z", SA, 2), P("M400 500 C412 466 436 470 440 500Z", SA, 2), E(126, 488, 6, 6, OC, K, 1.6)]
    # a Capybara parada na estrada, olhando a cerca (de lado, virada para a esquerda)
    capy, _ = bichos.capybara("corpo")
    f += Gl([c for c in capy if isinstance(c, dict)], "translate(640 528) scale(.62)")
    f += L.bemtevi(330, 412, .9, 1)   # um bem-te-vi pousado na cerca
    return f


# ------------------------------------------------------------------ certificado: a folha pintada (transparente fora)
CERT_VB = (0, 0, 1400, 990)

def certificado():
    f = []
    papel = "M34 40 C300 30 1100 34 1366 38 C1372 300 1368 700 1364 952 C1100 960 300 958 36 950 C30 700 32 300 34 40Z"
    f += [P(papel, "#f6efdc", 3.2)]
    # moldura dupla: fio terracota largo por fora, fio sálvia fino por dentro
    f += [R(84, 84, 1232, 822, "none", 7, stroke=TE, rx=6, vol=False), R(104, 104, 1192, 782, "none", 2.4, stroke=SA2, rx=4, vol=False)]
    # ramo sálvia correndo pelas bordas, com folhinhas alternadas e bolinhas terracota
    def ramo(x0, y0, x1, y1, n):
        out = []
        dx, dy = (x1 - x0) / n, (y1 - y0) / n
        nx, ny = (-dy, dx) if (dx or dy) else (0, 0)
        L_ = math.hypot(nx, ny) or 1; nx, ny = nx / L_, ny / L_
        d = f"M{x0} {y0} " + " ".join(f"Q{x0 + dx * (k + .5) + nx * (9 if k % 2 else -9):.0f} {y0 + dy * (k + .5) + ny * (9 if k % 2 else -9):.0f} {x0 + dx * (k + 1):.0f} {y0 + dy * (k + 1):.0f}" for k in range(n))
        out.append(T(d, SA2, 2.4))
        for k in range(n):
            cx, cy = x0 + dx * (k + .5), y0 + dy * (k + .5)
            s = 1 if k % 2 else -1
            ang = math.degrees(math.atan2(dy, dx)) + 40 * s
            out.append(G(f'<g transform="translate({cx + nx * 9 * s:.0f} {cy + ny * 9 * s:.0f}) rotate({ang:.0f})"><path d="M0 0 C6 -8 18 -8 24 0 C18 8 6 8 0 0Z" fill="{SA}" stroke="{K}" stroke-width="1.6"/></g>'))
            if k % 3 == 1:
                out.append(E(cx - nx * 12 * s, cy - ny * 12 * s, 4.5, 4.5, TE, K, 1.4))
        return out
    f += ramo(200, 134, 640, 134, 12) + ramo(760, 134, 1200, 134, 12)
    f += ramo(200, 856, 640, 856, 12) + ramo(760, 856, 1200, 856, 12)
    f += ramo(134, 230, 134, 760, 14) + ramo(1266, 230, 1266, 760, 14)
    # cantos: roseta terracota com miolo ocre e folhas
    for cx, cy in ((134, 134), (1266, 134), (134, 856), (1266, 856)):
        for a in range(0, 360, 90):
            f.append(G(f'<g transform="translate({cx} {cy}) rotate({a + 45})"><path d="M10 0 C20 -12 40 -12 50 0 C40 12 20 12 10 0Z" fill="{SA}" stroke="{K}" stroke-width="1.8"/></g>'))
        f += [P(_estrela(cx, cy, 30, .55), TE, 2.4), E(cx, cy, 10, 10, OC, K, 1.8)]
    # centros das bordas de cima e de baixo: florão com estrela
    for cy in (134, 856):
        f += [P(_estrela(700, cy, 26, .5), OC, 2.4), E(700, cy, 7, 7, TE, K, 1.6),
              T(f"M650 {cy} h-14 M750 {cy} h14", TE2, 2.4)]
    # filete fino interno (só um risco ocre), deixando o meio vazio para o texto
    f += [T("M180 210 H1220 M180 780 H1220", OC2, 1.6, .5)]
    return f


# ------------------------------------------------------------------ selo de cera terracota com a capivara em relevo
SELO_VB = (-120, -120, 240, 240)

def selo_cera():
    pts = []
    for k in range(28):
        a = k / 28 * 2 * math.pi
        r = 100 + 7 * math.sin(k * 2.3) + 5 * math.cos(k * 3.7) + (10 if k in (5, 6, 17) else 0)
        pts.append((r * math.cos(a), r * math.sin(a)))
    d = "M" + " ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    d = bichos._d(bichos._catmull(pts + pts[:3], 6)[6:-6])
    f = [P(d, TE, 3)]
    f += [E(0, 0, 76, 76, "#b85a3e", K, 2.4, vol=True), E(0, 0, 70, 70, "none", "#e08a6c", 2, op=.7)]
    f += [E(0, 0, 76, 76, "none", "#8e3a22", 3)]
    # anel de pontinhos em relevo
    f += [E(62 * math.cos(a / 20 * 2 * math.pi), 62 * math.sin(a / 20 * 2 * math.pi), 2.6, 2.6, "#e08a6c") for a in range(20)]
    # a capivara de perfil (cabeça e pescoço), em relevo: luz em cima à esquerda, sombra embaixo à direita
    cab = ("M30 40 C34 18 30 -2 22 -14 C14 -26 4 -34 -6 -36 C-20 -40 -34 -36 -44 -28 C-50 -22 -52 -12 -50 -2 "
           "C-48 6 -40 10 -30 10 C-20 10 -10 12 -4 18 C2 26 4 34 4 40Z")
    f += [G(f'<path d="{cab}" transform="translate(3 3)" fill="#8e3a22"/>')]
    f += [P(cab, "#d77457", 2.2)]
    f += [T("M-44 -28 C-34 -36 -18 -40 -6 -36 C4 -34 14 -26 22 -14", "#f0a487", 2.6, .8)]
    f += [P("M6 -36 C8 -46 16 -50 20 -42 C20 -36 14 -32 8 -32Z", "#c4664a", 1.8)]   # orelha
    f += [E(-14, -20, 3.4, 2.6, "#7a2e1a"), E(-46, -18, 2.4, 1.8, "#7a2e1a"), T("M-48 -4 C-42 0 -36 0 -30 -2", "#7a2e1a", 1.8)]
    f += [T("M-4 18 C0 4 10 -6 22 -10", "#a24a30", 1.6, .6)]
    # ramo em relevo sob o pescoço
    f += [T("M-36 46 C-18 54 18 54 36 46", "#8e3a22", 2.2)]
    f += [E(x, 50 - abs(x) * .08, 5, 2.6, "#e08a6c") for x in (-24, -10, 10, 24)]
    return f


# ------------------------------------------------------------------ página dupla da caderneta (passaporte) pautada
CAD_VB = (0, 0, 1200, 800)

def caderneta_pagina():
    f = [P("M30 60 C30 40 44 30 64 30 H1136 C1156 30 1170 40 1170 60 V740 C1170 760 1156 770 1136 770 H64 C44 770 30 760 30 740Z", SA2, 3.4)]
    f += [P("M60 66 C220 46 460 50 592 76 V746 C460 724 220 722 60 738Z", "#f6efdc", 2.8),
          P("M1140 66 C980 46 740 50 608 76 V746 C740 724 980 722 1140 738Z", "#f6efdc", 2.8)]
    # a pauta azul-acinzentada e a margem rosada
    for k in range(14):
        y = 140 + k * 42
        f.append(T(f"M96 {y} C250 {y-7} 420 {y-6} 566 {y+1} M634 {y+1} C780 {y-6} 950 {y-7} 1104 {y}", "#a9bcc8", 2.4, .95))
    f.append(T("M140 90 V720 M1060 90 V720", "#d98f80", 2.2, .9))
    f += [T("M596 80 V744", "#d8ccb0", 10, .7), T("M604 80 V744", "#d8ccb0", 10, .7)]   # a dobra no meio
    # costura no meio
    f.append(G('<path d="M600 84 V744" fill="none" stroke="#7d7468" stroke-width="3" stroke-dasharray="14 10"/>'))
    f.append(T("M592 76 C598 80 602 80 608 76", K, 2))
    # cantinhos de folha gastos e a fita terracota
    f += [P("M1140 738 L1100 734 C1112 726 1124 714 1132 700Z", "#efe6d0", 2)]
    f += [P("M820 30 V150 L838 132 L856 150 V30Z", TE, 2.4, vol=False)]
    return f
