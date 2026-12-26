"""Os 12 lugares de Igará para o topo da tela de cada mundo: img/lugar-NN.webp (1200 x 480).
Rodada 3 do crítico: cada lugar tem ponto de vista e ambiente próprios (sala em perspectiva, varanda, rua, praça,
feira, esquina), com figurantes pequenos da fauna brasileira. O assunto fica no terço do meio (o celular recorta o
centro em 4:3, x 280..920); o canto de baixo à direita (x > 860, y > 350) é chão claro e calmo, porque o CSS põe a
personagem ali por cima. Sem texto legível: os textos são só riscos."""
from bichos import P, T, E, K, Gl
from cena import R, janela, vaso, luminaria
import predios as PR

W, H = 1200, 480
TE, TE2, SA, SA2, OC, OC2, CR, MA, MA2, VI = "#c8664a", "#a6492a", "#8fb79a", "#3f6b4c", "#e9b06a", "#c98a3e", "#f6efdc", "#a8774f", "#7a5236", "#b4c9c4"
TXT = "#8a7a64"
PISO, PISO2 = "#efe2c6", "#d9c49e"     # chão claro das salas
CALC, CALC2 = "#ebe0c9", "#cdbb98"     # calçada


def G(conteudo, vol=False):
    return {"svg": conteudo, "volume": vol}

def riscos(x, y, w, n, passo=12, cor=TXT, sw=2.4):
    return [T(" ".join(f"M{x} {y + i * passo} h{w - (i % 3) * w * .18:.0f}" for i in range(n)), cor, sw, .8)]

def tela(x, y, w, h, moldura="#e9dfc6", fundo="#fbfaf4"):
    return [R(x, y, w, h, moldura, 2.8, rx=10), R(x + 7, y + 7, w - 14, h - 14, fundo, 1.8, rx=5, vol=False)]


# ------------------------------------------------------------------ ambientes
def sala(cor, chao=330, vp=(600, 170), pinceladas="#ffffff"):
    """Parede lisa de cal com pinceladas e o piso claro em perspectiva (lajotas que fogem para o ponto vp)."""
    f = [R(-10, -10, W + 20, chao + 12, cor, None, rx=0, vol=False)]
    for k in range(8):
        y = 30 + k * (chao - 40) / 8
        f.append(T(f"M-20 {y:.0f} C{W*.3:.0f} {y-14:.0f} {W*.6:.0f} {y+12:.0f} {W+20} {y-6:.0f}", pinceladas, 24, .22))
    f.append(R(-10, chao, W + 20, H - chao + 10, PISO, 2.6, rx=0))
    f.append(R(-10, chao - 7, W + 20, 9, MA2, 2, rx=1, vol=False))
    vx, vy = vp
    linhas = []
    for k in range(-8, 21):
        x0 = k * 70
        x1 = vx + (x0 - vx) * (H + 10 - vy) / (chao - vy)
        linhas.append(f"M{x0} {chao} L{x1:.0f} {H + 10}")
    f.append(T(" ".join(linhas), PISO2, 2, .7))
    y, d = chao, 18
    hs = []
    while y < H:
        y += d; d *= 1.35
        hs.append(f"M-10 {y:.0f} H{W + 10}")
    f.append(T(" ".join(hs), PISO2, 2, .6))
    return f

def ceu(cor="#e3ece6", nuvens=True):
    f = [R(-10, -10, W + 20, H + 20, cor, None, rx=0, vol=False)]
    for k in range(5):
        y = 30 + k * 46
        f.append(T(f"M-20 {y} C300 {y-16} 700 {y+14} 1220 {y-8}", "#f2f6f1", 20, .45))
    if nuvens:
        f += PR.nuvem(150, 70, 2.4, "#f7f9f5") + PR.nuvem(1060, 52, 2.0, "#f7f9f5")
    return f

def calcada(y0=360, rua=None):
    """Calçada clara de pedra portuguesa (riscos em onda) e, se pedir, a faixa da rua de terra atrás."""
    f = []
    if rua:
        f.append(R(-10, rua, W + 20, y0 - rua, "#d9c7a4", 2.4, rx=0))
    f.append(R(-10, y0, W + 20, H - y0 + 10, CALC, 2.6, rx=0))
    f.append(R(-10, y0 - 4, W + 20, 8, "#cdbb98", 2, rx=1, vol=False))
    ondas = []
    for r in range(4):
        y = y0 + 26 + r * 30
        ondas.append(f"M-20 {y} " + " ".join(f"q30 {-10 if (i + r) % 2 else 10} 60 0" for i in range(22)))
    f.append(T(" ".join(ondas), CALC2, 2.2, .55))
    return f

def casario(y, cores=(TE, OC, SA, CR, "#e8c9a8", SA2), alt=(110, 90, 130, 100, 120, 95), x0=-20, larg=150):
    """Fileira de casinhas ao fundo, pequenas e chapadas, para a rua não ficar vazia."""
    f = []
    x = x0
    for k in range(9):
        c = cores[k % len(cores)]; a = alt[k % len(alt)]
        f.append(R(x, y - a, larg - 6, a, c, 2.4, rx=2))
        f.append(P(f"M{x-6} {y-a} L{x+larg/2-3:.0f} {y-a-34} L{x+larg} {y-a}Z", [TE2, MA, TE, MA2][k % 4], 2.4))
        f.append(R(x + 20, y - a + 24, 30, 30, VI, 2, rx=1, vol=False))
        f.append(R(x + larg - 60, y - 52, 26, 52, [SA2, MA2, TE2][k % 3], 2, rx=1, vol=False))
        x += larg
    return f

def arvore(x, y, s=1.0):
    return [T(f"M{x} {y} C{x-4} {y-60*s:.0f} {x+6} {y-100*s:.0f} {x} {y-130*s:.0f}", MA2, 9 * s),
            E(x - 34 * s, y - 140 * s, 52 * s, 40 * s, SA, K, 2.6, vol=True), E(x + 30 * s, y - 150 * s, 50 * s, 42 * s, SA, K, 2.6, vol=True),
            E(x, y - 182 * s, 54 * s, 40 * s, "#a6c8ad", K, 2.6, vol=True)]


# ------------------------------------------------------------------ figurantes da fauna (pequenos, ao fundo)
def _bicho(x, y, s, vira, partes):
    """Cada parte num elemento próprio (o material separa preenchimento e lápis por elemento)."""
    return [G(f'<g transform="translate({x} {y}) scale({s * vira} {s})">{p}</g>', v) for p, v in partes]

def quati(x, y, s=1.0, vira=1):
    """Quati (Nasua nasua): corpo comprido castanho, focinho fino e alto, cauda anelada levantada."""
    pt = [('<path d="M-28 -12 C-48 -38 -54 -72 -40 -94 C-34 -98 -28 -96 -30 -88 C-42 -70 -38 -42 -18 -18Z" fill="#9c7350" stroke="#5a3a26" stroke-width="2.2"/>', True)]
    pt += [(f'<ellipse cx="{cx}" cy="{cy}" rx="6" ry="3.4" transform="rotate({r} {cx} {cy})" fill="#5a3a26"/>', False) for cx, cy, r in ((-27, -24, -30), (-38, -44, -10), (-41, -64, 5), (-37, -82, 25))]
    pt += [(f'<rect x="{lx}" y="-10" width="9" height="16" rx="4" fill="#6f5238" stroke="#5a3a26" stroke-width="1.8"/>', False) for lx in (-28, -16, 6, 16)]
    pt += [('<path d="M-34 -8 C-36 -28 10 -32 22 -20 C30 -24 44 -24 54 -17 L48 -11 C38 -12 30 -8 24 -5 C10 2 -30 4 -34 -8Z" fill="#a8805a" stroke="#5a3a26" stroke-width="2.4" stroke-linejoin="round"/>', True),
           ('<path d="M26 -26 L30 -35 L36 -26Z" fill="#a8805a" stroke="#5a3a26" stroke-width="2"/>', False),
           ('<path d="M34 -16 C40 -15 46 -14 52 -15 L48 -11 C42 -11 38 -12 34 -13Z" fill="#efe2c6"/>', False),
           ('<circle cx="34" cy="-20" r="2.4" fill="#2a1a10"/>', False), ('<circle cx="54" cy="-16" r="2.2" fill="#2a1a10"/>', False)]
    return _bicho(x, y, s, vira, pt)

def jabuti(x, y, s=1.0, vira=1):
    """Jabuti-piranga (Chelonoidis carbonarius): casco alto escuro com escudos ocre, manchas vermelhas nas patas e na cabeça."""
    pt = [('<path d="M30 -10 C40 -16 52 -13 56 -6 C52 -1 42 -1 32 -3Z" fill="#6f5b45" stroke="#5a3a26" stroke-width="2.2"/>', True),
          ('<circle cx="48" cy="-9" r="3" fill="#c8664a"/>', False), ('<circle cx="51" cy="-8" r="1.3" fill="#2a1a10"/>', False)]
    pt += [(f'<rect x="{lx}" y="-6" width="11" height="14" rx="5" fill="#6f5b45" stroke="#5a3a26" stroke-width="1.8"/>', False) for lx in (-30, -14, 10, 22)]
    pt += [(f'<circle cx="{lx + 5.5}" cy="2" r="2.4" fill="#c8664a"/>', False) for lx in (-30, -14, 10, 22)]
    pt += [('<path d="M-36 -4 C-34 -42 30 -44 34 -4Z" fill="#4e3e30" stroke="#5a3a26" stroke-width="2.6"/>', True),
           ('<path d="M-20 -14 l8 -10 h12 l6 10 l-6 9 h-12Z" fill="#e9b06a" stroke="#5a3a26" stroke-width="1.6"/>', False),
           ('<path d="M8 -14 l6 -9 h9 l5 9 l-5 8 h-9Z" fill="#e9b06a" stroke="#5a3a26" stroke-width="1.6"/>', False),
           ('<path d="M-31 -10 l5 -9 h6 l4 9 l-4 6 h-6Z" fill="#e9b06a" stroke="#5a3a26" stroke-width="1.6"/>', False),
           ('<rect x="-37" y="-6" width="72" height="5" rx="2" fill="#6f5b45" stroke="#5a3a26" stroke-width="1.6"/>', False)]
    return _bicho(x, y, s, vira, pt)

def arara(x, y, s=1.0, vira=1):
    """Arara-vermelha (Ara macao): vermelha, asa com faixa ocre e sálvia, cauda comprida, bico claro curvo."""
    return [G(f'<g transform="translate({x} {y}) scale({s * vira} {s})">'
              f'<path d="M-4 20 C-8 50 -12 70 -20 96 C-10 74 0 54 4 22Z" fill="#a6492a" stroke="#5a3a26" stroke-width="2"/>'
              f'<path d="M-12 -18 C-4 -30 14 -28 16 -14 C20 0 14 22 2 26 C-8 28 -16 14 -14 -2Z" fill="#c8664a" stroke="#5a3a26" stroke-width="2.4"/>'
              f'<path d="M-10 -2 C-2 0 8 6 10 20 C2 22 -6 16 -10 6Z" fill="#e9b06a" stroke="#5a3a26" stroke-width="1.8"/>'
              f'<path d="M-6 12 C0 16 6 20 8 26 C0 26 -6 22 -8 16Z" fill="#3f6b4c" stroke="#5a3a26" stroke-width="1.6"/>'
              f'<path d="M12 -20 C20 -20 24 -12 20 -6 C18 -10 15 -12 12 -12Z" fill="#efe6d2" stroke="#5a3a26" stroke-width="1.8"/>'
              f'<ellipse cx="6" cy="-18" rx="4.5" ry="3.5" fill="#f6efdc" stroke="#5a3a26" stroke-width="1.2"/><circle cx="6.5" cy="-18" r="1.6" fill="#2a1a10"/>'
              f'<path d="M-6 26 l-3 6 M2 26 l2 6" stroke="#5a3a26" stroke-width="2.4"/></g>', True)]

def bemtevi(x, y, s=1.0, vira=1):
    """Bem-te-vi (Pitangus sulphuratus): peito ocre, cabeça escura com a faixa branca."""
    return [G(f'<g transform="translate({x} {y}) scale({s * vira} {s})">'
              f'<path d="M-16 4 L-30 12 L-16 12Z" fill="#7a5236" stroke="#5a3a26" stroke-width="1.8"/>'
              f'<path d="M-18 6 C-16 -10 6 -14 12 -4 C14 8 4 16 -6 16 C-14 16 -18 12 -18 6Z" fill="#e9b06a" stroke="#5a3a26" stroke-width="2.2"/>'
              f'<path d="M-18 4 C-12 -6 0 -6 6 2 C0 8 -12 10 -18 4Z" fill="#7a5236" stroke="#5a3a26" stroke-width="1.6"/>'
              f'<path d="M0 -16 C8 -18 16 -12 14 -4 C8 -6 2 -6 -2 -8Z" fill="#3b2a1f" stroke="#5a3a26" stroke-width="1.8"/>'
              f'<path d="M1 -10 C6 -11 11 -9 14 -7" stroke="#f6efdc" stroke-width="2.4" fill="none"/>'
              f'<path d="M14 -8 L22 -7 L14 -5Z" fill="#3b2a1f"/><circle cx="9" cy="-12" r="1.3" fill="#f6efdc"/>'
              f'<path d="M-6 16 v6 M0 15 v6" stroke="#5a3a26" stroke-width="2"/></g>', True)]


def quati_em_pe(x, y, s=1.0, vira=1, braco=None):
    """Quati em pé nas patas de trás, de lado (focinho para +x). braco: o 'd' do braço erguido (padrão: para trás, alto)."""
    braco = braco or "M-10 -90 C-26 -110 -34 -134 -36 -158 C-30 -162 -24 -160 -24 -154 C-22 -132 -14 -112 0 -98Z"
    return _bicho(x, y, s, vira, [
        ('<path d="M18 -6 C40 -30 46 -64 38 -92 C44 -96 50 -94 48 -86 C56 -60 50 -24 26 0Z" fill="#9c7350" stroke="#5a3a26" stroke-width="2.2"/>', True),
        ('<ellipse cx="40" cy="-40" rx="7" ry="3.6" transform="rotate(-60 40 -40)" fill="#5a3a26"/>', False),
        ('<ellipse cx="44" cy="-66" rx="7" ry="3.6" transform="rotate(-80 44 -66)" fill="#5a3a26"/>', False),
        ('<rect x="-14" y="-14" width="12" height="18" rx="5" fill="#6f5238" stroke="#5a3a26" stroke-width="1.8"/>', False),
        ('<rect x="6" y="-14" width="12" height="18" rx="5" fill="#6f5238" stroke="#5a3a26" stroke-width="1.8"/>', False),
        ('<path d="M-18 -10 C-24 -50 -20 -96 -4 -114 C10 -126 28 -118 28 -98 C30 -66 24 -30 20 -10Z" fill="#a8805a" stroke="#5a3a26" stroke-width="2.6"/>', True),
        ('<path d="M-14 -40 C-6 -60 12 -62 18 -44 C14 -24 -8 -22 -14 -40Z" fill="#efe2c6"/>', False),
        ('<path d="M-6 -112 C-6 -136 14 -146 28 -138 L52 -132 L48 -124 C40 -122 32 -118 26 -112Z" fill="#a8805a" stroke="#5a3a26" stroke-width="2.4"/>', True),
        ('<path d="M30 -126 C38 -126 44 -126 50 -127 L48 -124 C42 -122 36 -122 30 -122Z" fill="#efe2c6"/>', False),
        ('<path d="M4 -138 L8 -150 L16 -140Z" fill="#a8805a" stroke="#5a3a26" stroke-width="2"/>', False),
        ('<circle cx="20" cy="-130" r="2.8" fill="#2a1a10"/>', False), ('<circle cx="52" cy="-129" r="2.6" fill="#2a1a10"/>', False),
        (f'<path d="{braco}" fill="#a8805a" stroke="#5a3a26" stroke-width="2.2"/>', True)])


# ------------------------------------------------------------------ peças repetidas
def monitor_mesa(x, y, s=1.0, tela_cor="#fbfaf4", conteudo="email"):
    """Monitor antigo de pé sobre uma mesa (y = tampo), com conteúdo de riscos."""
    w, h = 150 * s, 110 * s
    f = [P(f"M{x-18*s:.0f} {y} L{x-12*s:.0f} {y-14*s:.0f} H{x+12*s:.0f} L{x+18*s:.0f} {y}Z", "#d9cdb1", 2.2)]
    f += tela(x - w / 2, y - 14 * s - h, w, h, "#e9dfc6", tela_cor)
    x0, y0 = x - w / 2 + 12 * s, y - 14 * s - h + 12 * s
    f.append(R(x0, y0, w - 24 * s, 14 * s, SA, None, rx=2, vol=False))
    if conteudo == "email":
        for k in range(3):
            f.append(R(x0, y0 + (22 + k * 22) * s, w - 24 * s, 16 * s, "#fff1cf" if k == 0 else "#f1ece0", 1.2, rx=2, vol=False))
    else:
        f += riscos(x0 + 4 * s, y0 + 26 * s, (w - 34 * s), 4, 14 * s, TXT, 2.2 * s)
    return f

def mesa(x0, x1, y, cor="#d9b98c", pe=MA2, alt=90):
    return [R(x0, y, x1 - x0, 16, cor, 2.6, rx=3), R(x0 + 10, y + 16, 10, alt, pe, 2.2, rx=2), R(x1 - 20, y + 16, 10, alt, pe, 2.2, rx=2)]

def cadeira(x, y, s=1.0, cor=SA2):
    return [R(x - 22 * s, y - 70 * s, 44 * s, 40 * s, cor, 2.4, rx=6), R(x - 24 * s, y - 32 * s, 48 * s, 10 * s, cor, 2.2, rx=3),
            T(f"M{x-18*s:.0f} {y-22*s:.0f} L{x-22*s:.0f} {y} M{x+18*s:.0f} {y-22*s:.0f} L{x+22*s:.0f} {y}", MA2, 4 * s)]

def alerta(x, y, s=1.0):
    """Triângulo de alerta terracota com o ponto de exclamação (ícone, sem letras)."""
    return [P(f"M{x} {y-22*s:.0f} L{x+22*s:.0f} {y+16*s:.0f} H{x-22*s:.0f}Z", TE, 2.4),
            T(f"M{x} {y-8*s:.0f} V{y+3*s:.0f} M{x} {y+9*s:.0f} V{y+10*s:.0f}", CR, 4 * s)]


# ------------------------------------------------------------------ os lugares
def l01():  # telecentro por dentro: duas fileiras de mesas com computadores fugindo para o fundo, janela do rio
    f = sala("#dfe8dc", chao=300, vp=(600, 140))
    f += janela(70, 50, 210, 150)
    f += luminaria(470, -10, 30) + luminaria(760, -10, 30)
    f += [R(880, 70, 210, 150, MA2, 2.8, rx=4), R(894, 84, 182, 122, "#d9b98c", 2, rx=2, vol=False)]
    for k, c in enumerate((CR, "#f3d9a0", "#dbe8dc", CR)):
        f.append(R(906 + (k % 2) * 86, 94 + (k // 2) * 56, 74, 46, c, 1.8, rx=1, vol=False))
    # fileira do fundo (menor) e da frente (maior), em perspectiva
    f += mesa(420, 780, 268, "#d9b98c", MA2, 40)
    for x in (480, 600, 720):
        f += monitor_mesa(x, 268, .55)
    f += mesa(300, 830, 340, "#d9b98c", MA2, 120)
    for x, c in ((390, "#fbfaf4"), (565, "#fbfaf4"), (740, "#fbfaf4")):
        f += monitor_mesa(x, 340, .95, c)
        f += [R(x - 50, 344, 70, 10, "#efe6d2", 1.8, rx=3, vol=False), E(x + 40, 349, 8, 5, "#efe6d2", K, 1.6)]
    f += cadeira(390, 470, .9) + cadeira(565, 470, .9, TE)
    f += arara(330, 160, .9)
    f += vaso(140, 400, .9)
    return f

def l02():  # sala do arquivo: gaveteiros altos em fileira, uma gaveta aberta com pastas, escada de rodinhas, jabuti
    f = sala("#f1e6cc", chao=350, vp=(600, 200))
    f += [R(40, 40, 230, 12, MA, 2.4, rx=2, vol=False), R(40, 140, 230, 12, MA, 2.4, rx=2, vol=False)]
    for k in range(4):
        f += [R(54 + k * 52, 0 + (k % 2) * 8, 44, 40 - (k % 2) * 8, [CR, "#e3d8bf", "#f3d9a0", SA][k], 2, rx=2),
              R(54 + k * 52, 100, 44, 40, ["#f3d9a0", SA, CR, "#e3d8bf"][k], 2, rx=2)]
    for i, x in enumerate((320, 450, 580, 710)):
        f += [R(x, 70, 120, 290, [OC, OC2, OC, OC2][i], 2.8, rx=4)]
        for k in range(5):
            y = 82 + k * 54
            if i == 1 and k == 2:
                continue
            f += [R(x + 10, y, 100, 46, "#f1c27d", 2, rx=2, vol=False), R(x + 44, y + 19, 32, 8, MA2, 1.6, rx=3, vol=False),
                  R(x + 46, y + 6, 28, 9, CR, 1.4, rx=1, vol=False)]
    # gaveta aberta do segundo gaveteiro, puxada para a frente, com pastas suspensas coloridas
    f += [P("M458 190 L440 250 H572 L554 190Z", "#f6d9a4", 2.6, vol=False), R(440, 250, 132, 32, "#f1c27d", 2.4, rx=2)]
    for k, c in enumerate((SA, TE, CR, SA2, OC, CR)):
        f.append(P(f"M{454 + k * 19} 246 L{458 + k * 19} {178 - (k % 3) * 8} H{472 + k * 19} L{474 + k * 19} 246Z", c, 1.8, vol=False))
    f += [R(492, 262, 30, 8, MA2, 1.6, rx=3, vol=False)]
    # uma pasta aberta caída no chão e a escada de rodinhas
    f += [P("M610 420 L700 404 L716 440 L626 456Z", SA, 2.4, vol=False), P("M626 456 L716 440 L738 452 L648 470Z", CR, 2, vol=False)]
    f += [T("M860 360 L900 120 M920 360 L950 120", MA2, 7), T("M872 300 H930 M880 250 H935 M888 200 H940 M894 150 H945", MA2, 5),
          E(860, 366, 7, 7, K), E(922, 366, 7, 7, K)]
    f += jabuti(190, 430, 1.1)
    return f

def l03():  # varanda de casa: o roteador na janela com o sinal, a rede de dormir, os vasos e o bem-te-vi
    f = ceu("#e6eee6", nuvens=False)
    # parede da casa de frente, terracota clara, com janela grande no meio e o telhado da varanda
    f += [R(-10, 40, W + 20, 300, "#eedcc2", None, rx=0, vol=False)]
    for k in range(6):
        y = 60 + k * 44
        f.append(T(f"M-20 {y} C300 {y-10} 700 {y+10} 1220 {y-6}", "#f4e7d3", 20, .4))
    f += [P("M-20 40 L60 -6 H1140 L1220 40Z", TE, 2.8), T(" ".join(f"M{x} 40 L{x + 10} -2" for x in range(-10, 1220, 26)), TE2, 2, .7)]
    f += [R(470, 100, 260, 190, MA2, 3, rx=6), R(486, 116, 228, 158, "#dfe9df", 2.4, rx=3, vol=False),
          T("M600 116 V274 M486 195 H714", MA2, 4)]
    f += [R(470, 286, 260, 16, MA, 2.4, rx=2)]
    # roteador no peitoril com três antenas e as ondas grandes
    f += [R(548, 250, 104, 36, "#efe6d2", 2.6, rx=6)] + [E(566 + k * 18, 270, 3.5, 3.5, SA2) for k in range(4)]
    f += [T("M560 250 L550 196 M600 250 V190 M640 250 L650 196", K, 4)]
    f += [T("M566 170 C578 150 622 150 634 170 M548 156 C566 122 634 122 652 156 M530 142 C552 96 648 96 670 142", TE2, 5)]
    # pilares da varanda e a rede de dormir entre eles
    f += [R(130, 30, 26, 330, MA, 2.6, rx=2), R(1040, 30, 26, 330, MA, 2.6, rx=2)]
    f += [P("M156 120 C200 250 380 260 430 150 C380 230 210 230 156 120Z", OC, 2.6, vol=True),
          T("M170 150 C230 230 360 236 412 170 M190 170 C240 222 350 226 396 186", TE, 4, .9),
          T("M156 120 L178 160 M430 150 L410 182", K, 2)]
    # chão de tábuas claras da varanda
    f.append(R(-10, 350, W + 20, H - 340, "#ead7b2", 2.6, rx=0))
    f.append(T(" ".join(f"M-10 {y} H{W + 10}" for y in (380, 414, 452)), "#d2b98c", 2.2, .7))
    f += vaso(330, 360, .9) + vaso(770, 360, .7)
    f += bemtevi(1000, 100, 1.4, -1)
    return f

def l04():  # rua em frente aos Correios: fachada ocre ao fundo, caixa de correio amarela, bicicleta com a bolsa de cartas
    f = ceu()
    f += casario(250, alt=(80, 70, 90, 76, 84, 70), larg=150)
    f += calcada(330, rua=250)
    # a agência: fachada ocre larga com a faixa sálvia, porta e vitrines
    f += [R(340, 70, 520, 270, OC, 2.8, rx=3), R(330, 56, 540, 26, OC2, 2.6, rx=3), R(380, 92, 440, 40, SA2, 2.4, rx=3),
          T("M420 112 h80 M540 112 h60 M640 112 h120", CR, 4, .8)]
    f += PR.envelope(600, 128, 40, 26)
    f += [R(370, 160, 130, 110, VI, 2.4, rx=2, vol=False), R(700, 160, 130, 110, VI, 2.4, rx=2, vol=False),
          R(550, 170, 100, 170, SA2, 2.6, rx=3), E(632, 258, 4, 4, OC)]
    for x in (390, 720):
        for k in range(3):
            f.append(R(x + k * 32, 230 - (k % 2) * 8, 28, 20, [CR, "#f3d9a0", CR][k], 1.6, rx=1, vol=False))
    # caixa de correio amarela na calçada, com a boca e uma carta entrando
    f += [R(450, 300, 18, 110, MA2, 2.4, rx=2), R(400, 230, 118, 100, "#d9a55a", 3, rx=16), R(400, 248, 118, 12, OC2, 2, rx=2, vol=False),
          R(424, 276, 70, 10, K, None, rx=4, vol=False)]
    f += [G('<g transform="rotate(-12 470 268)"><rect x="440" y="252" width="56" height="34" fill="#f6efdc" stroke="#5a3a26" stroke-width="2.2"/><path d="M440 252 L468 272 L496 252" fill="none" stroke="#5a3a26" stroke-width="2"/></g>')]
    # bicicleta do carteiro encostada, com a bolsa de cartas no bagageiro
    f += [E(640, 420, 40, 40, "none", K, 4), E(770, 420, 40, 40, "none", K, 4), E(640, 420, 4, 4, K), E(770, 420, 4, 4, K),
          T("M640 420 L690 368 L752 368 L770 420 M690 368 L712 420 L752 368 M712 420 L640 420 M752 368 L744 340 M730 340 H760 M690 368 L684 350 M672 348 H700", TE2, 5),
          R(616, 330, 74, 46, OC2, 2.4, rx=6), T("M622 340 h56", K, 2), PR.envelope(640, 340, 28, 16)[0]]
    f += quati(220, 440, .9)
    return f

def l05():  # papelaria e gráfica: varal de folhas, a impressora grande soltando a folha, resmas e lápis
    f = sala("#efe5d4", chao=330, vp=(600, 160))
    f += [T("M40 40 C400 90 800 90 1160 40", K, 2.4)]
    for k in range(9):
        x = 110 + k * 116; y = 62 + abs(4 - k) * -4 + 22
        f.append(G(f'<g transform="rotate({[-5, 4, -3, 5, -2, 4, -4, 3, -5][k]} {x} {y})"><rect x="{x-30}" y="{y}" width="60" height="78" fill="{[CR, "#f3d9a0", "#dbe8dc", CR, "#f6e0d2", CR, "#f3d9a0", "#dbe8dc", CR][k]}" stroke="#5a3a26" stroke-width="2.2"/><path d="M{x-20} {y+18} h40 M{x-20} {y+30} h34 M{x-20} {y+42} h40 M{x-20} {y+54} h22" stroke="#8a7a64" stroke-width="2.2" opacity=".8"/></g>'))
        f.append(R(x - 4, y - 8, 8, 16, MA, 1.4, rx=1, vol=False))
    f += [R(60, 210, 250, 12, MA, 2.4, rx=2, vol=False)]
    for k in range(5):
        f += [R(70 + k * 46, 150 - (k % 2) * 10, 40, 60 + (k % 2) * 10, [TE, SA, OC, "#e3eef0", CR][k], 2, rx=2)]
    f += mesa(360, 840, 320, "#e6d2ac", MA2, 120)
    f += [R(430, 200, 330, 120, "#e3d8bf", 3, rx=14), R(470, 176, 250, 30, "#d9cdb1", 2.4, rx=5),
          R(452, 252, 286, 14, "#4a4540", None, rx=3, vol=False), E(724, 224, 8, 8, SA, K, 1.8), E(700, 224, 8, 8, OC, K, 1.8),
          R(470, 136, 160, 46, CR, 2.2, rx=1, vol=False)]
    f += [P("M480 258 L468 334 H724 L712 258Z", "#fbfaf4", 2.4, vol=False)] + riscos(500, 280, 190, 3, 15)
    f += [R(790, 268, 34, 52, TE, 2.2, rx=4)] + [T(f"M{796 + k * 9} 268 L{793 + k * 9} 222", [OC, SA2, TE2][k], 6) for k in range(3)]
    f += bemtevi(1080, 34, 1.2, -1)
    return f

def l06():  # mercadinho: prateleiras de potes, cacho de banana, o balcão sálvia com a balança, a caderneta de fiado e a calculadora
    f = sala("#f3e4c8", chao=330, vp=(600, 160))
    for r in range(3):
        y = 90 + r * 80
        for x0, x1 in ((40, 330), (870, 1160)):
            f += [R(x0, y, x1 - x0, 10, MA, 2.2, rx=2, vol=False)]
            for k in range(int((x1 - x0) / 56)):
                x = x0 + 10 + k * 56
                f += [R(x, y - 46, 40, 46, [CR, "#f3d9a0", "#e3eef0", CR, "#f6e0d2"][(k + r) % 5], 2, rx=6),
                      R(x - 2, y - 52, 44, 10, [TE, SA, OC, SA2, TE][(k + r) % 5], 1.8, rx=3, vol=False)]
    f += [T("M520 0 V60", K, 2.4)] + [P(f"M{520 + dx} 60 C{510 + dx} 90 {518 + dx} 120 {534 + dx} 130 C{530 + dx} 110 {526 + dx} 86 {528 + dx} 60Z", "#d9a55a", 2, vol=False) for dx in (-22, -10, 2, 14)]
    # balcão pintado de sálvia, só no meio
    f += [R(360, 250, 480, 120, SA, 2.8, rx=4), R(346, 236, 508, 20, "#e6d2ac", 2.6, rx=4),
          T(" ".join(f"M{x} 262 V362" for x in range(400, 840, 60)), SA2, 2, .5)]
    f += [T("M450 236 V140 M380 140 H520", K, 4), E(450, 136, 8, 8, OC, K, 2.2),
          P("M352 184 Q380 210 408 184Z", OC, 2.6, vol=False), P("M492 184 Q520 210 548 184Z", OC, 2.6, vol=False),
          T("M380 140 L356 184 M380 140 L404 184 M520 140 L496 184 M520 140 L544 184", K, 2), E(370, 176, 12, 10, TE, K, 2), E(388, 178, 10, 9, OC, K, 2)]
    f += [P("M590 234 L600 186 H680 L686 234Z", CR, 2.4, vol=False), P("M686 234 L680 186 H760 L774 234Z", CR, 2.4, vol=False)]
    f += riscos(608, 200, 64, 3, 10, TXT, 2) + riscos(692, 200, 66, 3, 10, TXT, 2)
    f += [R(788, 176, 56, 58, SA2, 2.4, rx=6), R(796, 184, 40, 12, "#cfe2d4", 1.4, rx=2, vol=False)] + [R(796 + (k % 3) * 14, 202 + (k // 3) * 12, 10, 8, CR, 1.2, rx=2, vol=False) for k in range(6)]
    f += [R(200, 380, 90, 60, MA, 2.4, rx=2)] + [E(220 + j * 25, 378, 12, 12, [OC, TE, SA][j], K, 1.6) for j in range(3)]
    f += bemtevi(1020, 300 - 80 * 2 - 52, 1.1)
    return f

def l07():  # praça: o quiosque com a nuvem grande pousada no telhado, o varal de fotos subindo, a árvore com a arara
    f = ceu("#e3eee9", nuvens=False)
    f += casario(300, alt=(70, 60, 80, 66, 74, 62), larg=140)
    f += calcada(300)
    f += arvore(160, 380, 1.3) + arvore(1060, 360, 1.0)
    # quiosque: base sálvia, telhado curvo e a nuvem grande em cima com as setas
    qq = [R(470, 200, 260, 170, SA, 2.8, rx=4), R(490, 220, 220, 80, VI, 2.2, rx=3, vol=False), R(570, 300, 60, 70, SA2, 2.4, rx=2),
          P("M450 204 C520 170 680 170 750 204Z", TE, 2.8)]
    qq += [P("M470 160 C380 160 376 100 446 88 C442 26 540 0 586 50 C620 12 710 24 706 90 C772 94 776 160 706 160Z", "#f7faf6", 3.4),
          T("M500 88 C510 66 540 58 566 64 M640 54 C660 50 690 60 700 76", "#dfe9df", 6, .9),
          T("M556 130 V82 M536 102 L556 82 L576 102 M630 82 V130 M610 110 L630 130 L650 110", SA2, 6)]
    f += Gl(qq, "translate(600 392) scale(.72) translate(-600 -370)")
    # varal de fotos do quiosque até a árvore
    f += [T("M506 290 C400 290 300 272 220 250", K, 2.4)]
    for k in range(4):
        x = 430 - k * 64; y = 252 + (k in (1, 2)) * 8
        f.append(G(f'<g transform="rotate({[-6, 4, -3, 5][k]} {x} {y})"><rect x="{x-24}" y="{y}" width="48" height="56" fill="#fbfaf4" stroke="#5a3a26" stroke-width="2.2"/><rect x="{x-19}" y="{y+5}" width="38" height="36" fill="{[VI, SA, OC, "#e3eef0"][k]}" stroke="#5a3a26" stroke-width="1.4"/><path d="M{x-19} {y+36} L{x-6} {y+22} L{x+4} {y+32} L{x+10} {y+26} L{x+19} {y+36}" fill="#3f6b4c" stroke="#5a3a26" stroke-width="1.2"/></g>'))
    f += [R(250, 380, 120, 14, MA, 2.4, rx=3), R(260, 394, 10, 30, MA2, 2, rx=2), R(350, 394, 10, 30, MA2, 2, rx=2)]
    f += arara(120, 190, .9)
    return f

def l08():  # chaveiro de rua: o quiosque estreito com o painel de chaves, cadeados pendurados, a chave enorme no braço de ferro
    f = ceu()
    f += casario(280, alt=(90, 80, 104, 86, 96, 80), larg=150)
    f += calcada(330, rua=280)
    f += [R(420, 90, 360, 260, SA2, 2.8, rx=4), P("M400 92 L440 54 H760 L800 92Z", TE, 2.8), R(440, 110, 320, 170, "#d9b98c", 2.4, rx=3)]
    for r in range(3):
        for c in range(7):
            x, y = 466 + c * 45, 128 + r * 50
            f.append(E(x, y, 3, 3, MA2))
            f += PR.chave(x, y + 22, .9, 90 + (c % 3 - 1) * 6)
    f += [R(440, 290, 320, 50, "#e6d2ac", 2.4, rx=3)]
    f += [R(480, 268, 110, 30, "#c9c2b0", 2.4, rx=5), E(520, 262, 16, 16, "#d8d2c2", K, 2.2), E(520, 262, 5, 5, MA2)]
    for k, x in enumerate((640, 690, 735)):
        f += [T(f"M{x} 268 V{254 - k * 3} C{x} {236 - k * 3} {x + 30} {236 - k * 3} {x + 30} {254 - k * 3} V268", K, 5),
              R(x - 8, 266, 46, 34, [OC, SA, TE][k], 2.4, rx=6), E(x + 15, 280, 4, 5, K)]
    # braço de ferro com a chave enorme pendurada
    f += [T("M780 120 H900 M860 120 V150", K, 5)] + PR.chave(880, 190, 4, 90)
    f += jabuti(280, 440, 1.0)
    return f

def l09():  # posto da prefeitura: guichês, o painel de senha, a fila com pedestais e o totem de senha
    f = sala("#e2ebe4", chao=320, vp=(600, 150))
    f += [R(60, 130, 140, 70, "#8a5a3a", 2.8, rx=8), R(72, 142, 116, 46, "#5a3a26", None, rx=4, vol=False),
          T("M88 154 h28 M88 166 h40 M138 154 h34 M138 166 h22", OC, 6)]
    for k in range(3):
        x = 300 + k * 200
        f += [R(x, 60, 170, 140, CR, 2.6, rx=4), R(x + 14, 74, 142, 96, VI, 2, rx=3, vol=False), E(x + 85, 44, 16, 16, [TE, SA, OC][k], K, 2.4)]
    f += [R(280, 200, 620, 112, "#e6d2ac", 2.8, rx=4), R(268, 190, 644, 18, "#efe2c6", 2.4, rx=3)]
    for x in (210, 340, 470):
        f += [T(f"M{x} 450 V360", K, 6), E(x, 356, 8, 8, OC, K, 2), E(x, 452, 18, 5, MA2, None)]
    f += [T("M210 366 C275 396 275 396 340 366 M340 366 C405 396 405 396 470 366", TE, 6)]
    # bancos de espera à esquerda e o totem no meio-direita
    f += [R(40, 380, 120, 14, SA2, 2.4, rx=3), R(48, 394, 10, 40, MA2, 2, rx=2), R(142, 394, 10, 40, MA2, 2, rx=2)]
    f += [R(940, 170, 100, 200, SA2, 2.8, rx=12), R(954, 186, 72, 60, "#e6ebe6", 2, rx=4, vol=False),
          R(960, 196, 60, 12, SA, None, rx=2, vol=False), R(974, 272, 32, 6, K, None, rx=2, vol=False),
          P("M976 276 H1004 L1002 318 L990 312 L978 318Z", CR, 2, vol=False), T("M982 290 h16 M982 300 h12", TE2, 2),
          E(990, 372, 56, 8, "#cdbb98", None)]
    f += quati(560, 450, .8, -1)
    return f

def l10():  # GOLPES: feira na praça, o ambulante com o bilhete premiado falso e, na frente, o orelhão tocando com o alerta
    f = ceu()
    # barracas da feira ao fundo
    for k, (x, c) in enumerate(((-30, TE), (250, SA2), (690, OC2), (960, TE))):
        f += [R(x + 20, 170, 6, 150, MA2, 2, rx=1), R(x + 240, 170, 6, 150, MA2, 2, rx=1)]
        f += PR.toldo(x, x + 266, 150, 44, c, CR)
        f += [R(x + 20, 250, 226, 60, "#e6d2ac", 2.4, rx=3)] + [E(x + 50 + j * 36, 248, 14, 10, [OC, TE, SA, "#d9a55a", TE, OC][j], K, 1.8) for j in range(6)]
    f += calcada(310)
    # o ambulante (um quati em pé) segurando o bilhete premiado gigante com estrela, e a mesinha com mais bilhetes
    f += [R(470, 330, 140, 12, "#e6d2ac", 2.4, rx=2), T("M482 342 L474 420 M598 342 L606 420", MA2, 5)]
    for k in range(4):
        f.append(G(f'<g transform="rotate({[-8, 4, -3, 6][k]} {500 + k * 26} 322)"><rect x="{486 + k * 26}" y="308" width="34" height="20" fill="#f3d9a0" stroke="#5a3a26" stroke-width="1.6"/></g>'))
    # o ambulante: um quati em pé, de lado, com o braço erguido segurando o bilhete premiado gigante
    f += quati_em_pe(668, 432, 1.0, 1)
    f += [G('<g transform="rotate(-8 600 250)"><rect x="530" y="200" width="150" height="90" rx="6" fill="#f3d9a0" stroke="#5a3a26" stroke-width="3"/>'
            '<rect x="540" y="210" width="130" height="70" rx="3" fill="none" stroke="#c98a3e" stroke-width="2.4" stroke-dasharray="6 5"/>'
            '<path d="M605 222 L613 240 L632 241 L617 253 L622 272 L605 261 L588 272 L593 253 L578 241 L597 240Z" fill="#c8664a" stroke="#5a3a26" stroke-width="2"/>'
            '<path d="M548 232 h24 M548 244 h18 M640 232 h20 M644 244 h16" stroke="#8a7a64" stroke-width="2.4"/></g>')]
    # faixa da feira pendurada torta entre as barracas: sem texto, só a estrela grande e as moedas (serve em PT e EN)
    f += [T("M520 126 C620 140 760 140 900 122", MA2, 2.4),
          G('<g transform="rotate(-3 710 150)"><path d="M560 128 H880 L866 150 L880 172 H560 L574 150Z" fill="#f2d6c9" stroke="#5a3a26" stroke-width="2.8"/></g>', True),
          G('<g transform="rotate(-3 710 150)"><path d="M720.0 130.0 L725.2 143.9 L740.0 144.5 L728.4 153.7 L732.3 168.0 L720.0 159.8 L707.7 168.0 L711.6 153.7 L700.0 144.5 L714.8 143.9Z" fill="#e9b06a" stroke="#5a3a26" stroke-width="2.4" stroke-linejoin="round"/></g>'),
          G('<g transform="rotate(-3 710 150)"><path d="M650.0 142.0 L652.7 149.3 L660.5 149.6 L654.4 154.4 L656.5 161.9 L650.0 157.6 L643.5 161.9 L645.6 154.4 L639.5 149.6 L647.3 149.3Z" fill="#c8664a" stroke="#5a3a26" stroke-width="2" stroke-linejoin="round"/>'
            '<path d="M790.0 142.0 L792.7 149.3 L800.5 149.6 L794.4 154.4 L796.5 161.9 L790.0 157.6 L783.5 161.9 L785.6 154.4 L779.5 149.6 L787.3 149.3Z" fill="#c8664a" stroke="#5a3a26" stroke-width="2" stroke-linejoin="round"/></g>'),
          G('<g transform="rotate(-3 710 150)"><circle cx="604" cy="150" r="11" fill="#e2a84b" stroke="#5a3a26" stroke-width="2"/><circle cx="604" cy="150" r="6" fill="none" stroke="#a6492a" stroke-width="1.6"/>'
            '<circle cx="836" cy="150" r="11" fill="#e2a84b" stroke="#5a3a26" stroke-width="2"/><circle cx="836" cy="150" r="6" fill="none" stroke="#a6492a" stroke-width="1.6"/></g>'),
          T("M720 116 v-10 M748 122 l8 -8 M692 122 l-8 -8", TE2, 3)]
    # em primeiro plano, o celular com a mensagem que imita o governo: selo oficial torto, faixa de cabeçalho
    # "oficial" desalinhada e um botão chamativo; o triângulo de alerta avisa que é golpe
    f += [G('<g transform="rotate(-7 330 280)">'
            '<rect x="250" y="110" width="170" height="330" rx="26" fill="#3d3a36" stroke="#5a3a26" stroke-width="3.2"/>'
            '<rect x="262" y="134" width="146" height="286" rx="12" fill="#fbf6ea" stroke="#2a2622" stroke-width="1.6"/>'
            '<rect x="262" y="134" width="146" height="34" fill="#3f6b4c"/>'
            '<path d="M276 146 h70 M276 156 h44" stroke="#f6efdc" stroke-width="3"/>'
            '<g transform="rotate(17 335 205)"><circle cx="335" cy="205" r="25" fill="#e2a84b" stroke="#5a3a26" stroke-width="2.6"/>'
            '<circle cx="335" cy="205" r="18" fill="none" stroke="#a6492a" stroke-width="2" stroke-dasharray="4 3"/>'
            '<path d="M335 192 L339 202 L350 202 L341 209 L344 220 L335 213 L326 220 L329 209 L320 202 L331 202Z" fill="#a6492a"/></g>'
            '<path d="M276 246 h118 M276 260 h96 M276 274 h110 M276 288 h70" stroke="#8a7a64" stroke-width="3"/>'
            '<rect x="278" y="306" width="114" height="42" rx="21" fill="#c8664a" stroke="#5a3a26" stroke-width="2.6"/>'
            '<path d="M300 327 h60" stroke="#fff6e6" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M284 362 h102 M284 374 h80" stroke="#cdbb98" stroke-width="2.4"/>'
            '</g>')]
    f += [T("M402 300 l14 -6 M404 320 l18 0 M402 340 l14 6", TE2, 4)]   # o botão "pisca"
    f += [P("M150 74 h104 a14 14 0 0 1 14 14 v52 a14 14 0 0 1 -14 14 h-40 l12 26 l-36 -26 h-40 a14 14 0 0 1 -14 -14 v-52 a14 14 0 0 1 14 -14Z", CR, 2.8)]
    f += alerta(201, 116, 1.25)
    return f

def l11():  # banca de jornal na esquina: jornais pendurados, revistas, a lupa enorme sobre a notícia e o jabuti lendo
    f = ceu()
    f += casario(270, alt=(100, 86, 112, 94, 104, 88), larg=150)
    f += calcada(320, rua=270)
    f += [R(-10, 320, 300, 14, "#d9c7a4", 2, rx=0), T("M290 334 L300 480", CALC2, 3, .6)]   # a esquina: a rua que dobra
    f += [R(330, 60, 540, 300, SA, 2.8, rx=4), P("M310 62 L350 22 H850 L890 62Z", SA2, 2.8), R(350, 82, 500, 170, "#e9e4cf", 2.4, rx=2, vol=False)]
    f += [T("M360 100 H840", K, 2)]
    for k in range(7):
        x = 380 + k * 72
        f += PR.jornal(x, 192, 56, 82, [CR, "#f3d9a0", CR, "#e3eef0", CR, "#f6e0d2", CR][k], [-3, 2, -2, 3, -1, 2, -3][k])
        f += [R(x - 4, 100, 8, 12, MA, 1.4, rx=1, vol=False)]
    f += [R(330, 260, 540, 100, "#e6d2ac", 2.6, rx=3)]
    for k in range(5):
        f += [R(360 + k * 60, 246 - (k % 2) * 6, 50, 30, [TE, OC, SA, CR, TE][k], 2, rx=2)]
    f += PR.jornal(700, 290, 160, 36, CR, -3)
    f += [T("M736 238 L800 290", MA2, 16), E(696, 210, 50, 50, VI, K, 4.4), E(696, 210, 42, 42, "#dceef0", None, vol=False),
          T("M672 196 h44 M672 212 h52 M672 228 h30", TXT, 3.4), T("M664 186 q10 -16 30 -18", "#fbfaf4", 4)]
    f += jabuti(560, 440, 1.0, -1)
    f += bemtevi(860, 18, 1.0, -1)
    return f

def l12():  # IA: balcão de atendimento da biblioteca, estantes ao fundo e a tela grande de conversa; o quati consulta
    f = sala("#e7e3d2", chao=330, vp=(600, 160))
    # estantes de livros ao fundo, dos dois lados (biblioteca)
    for x0 in (30, 880):
        f += [R(x0, 40, 290, 290, MA, 2.8, rx=3), R(x0 + 12, 52, 266, 266, "#8f6644", 2, rx=2, vol=False)]
        for k in range(4):
            y = 52 + k * 66
            f += [R(x0 + 12, y + 58, 266, 8, MA2, 1.8, rx=0, vol=False)]
            j, x = 0, x0 + 16
            while x < x0 + 270:
                w = 14 + (j * 7 + k * 5) % 12
                h = 40 + (j * 11 + k * 3) % 16
                inc = (j + k) % 9 == 4
                cor = [TE, OC, SA2, CR, "#a6492a", SA, OC2, "#e8c9a8"][(j * 3 + k) % 8]
                if inc:
                    f.append(G(f'<g transform="rotate(14 {x} {y + 58})"><rect x="{x}" y="{y + 58 - h}" width="{w}" height="{h}" rx="1.5" fill="{cor}" stroke="#5a3a26" stroke-width="1.6"/></g>'))
                    x += w + 12
                else:
                    f += [R(x, y + 58 - h, w, h, cor, 1.6, rx=1.5, vol=False)]
                    x += w + 2
                j += 1
    # a tela grande de conversa pendurada atrás do balcão: balões alternados (pergunta à esquerda, resposta à direita)
    f += [T("M520 30 V58 M680 30 V58", "#8f887a", 3)]
    f += tela(430, 58, 340, 200, "#e9dfc6", "#fbfaf4")
    f += [P("M460 84 H600 A10 10 0 0 1 610 94 V118 A10 10 0 0 1 600 128 H492 L474 144 L478 128 H460 A10 10 0 0 1 450 118 V94 A10 10 0 0 1 460 84Z", "#f2d6c9", 2.2, vol=False)]
    f += riscos(466, 100, 126, 2, 14, TE2, 3)
    f += [P("M600 150 H740 A10 10 0 0 1 750 160 V200 A10 10 0 0 1 740 210 H724 L728 228 L708 210 H600 A10 10 0 0 1 590 200 V160 A10 10 0 0 1 600 150Z", SA, 2.2, vol=False)]
    f += riscos(606, 166, 128, 3, 14, SA2, 3)
    f += [E(470, 236, 5, 5, TXT), E(486, 236, 5, 5, TXT), E(502, 236, 5, 5, TXT)]
    # o balcão de atendimento (frente de madeira clara) com a pilha de livros e a plaquinha de campainha
    f += [R(350, 268, 500, 18, "#e6d2ac", 2.6, rx=3), R(362, 286, 476, 78, MA, 2.8, rx=2)]
    f += [T("M362 312 H838 M362 338 H838", MA2, 1.8, .6)]
    f += [R(660, 244, 70, 12, TE, 2, rx=2), R(666, 232, 60, 12, SA2, 2, rx=2), R(662, 220, 66, 12, OC, 2, rx=2)]
    f += [E(800, 262, 18, 6, "#c9c2b0", K, 2), P("M786 262 C786 244 814 244 814 262Z", OC, 2.2), E(800, 242, 3, 3, K)]
    # o quati em pé diante do balcão, consultando a tela: focinho erguido e a mão apontando os balões
    f += [E(400, 432, 46, 8, "#3a2a1c", op=.16)]
    f += quati_em_pe(400, 430, 1.1, 1, "M8 -98 C24 -104 42 -110 62 -118 C68 -119 71 -112 66 -108 C46 -98 28 -90 14 -84Z")
    f += bemtevi(1100, 30, .9, -1)
    return f


LUGARES = {1: l01, 2: l02, 3: l03, 4: l04, 5: l05, 6: l06, 7: l07, 8: l08, 9: l09, 10: l10, 11: l11, 12: l12}
# a pintura é feita em 1200 x 480 e sai inteira (cada cena já é composta para o quadro)
RECORTE = (0, 0, 1200, 480)
