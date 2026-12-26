"""Os 12 lugares de Igará como PRÉDIOS da vila (rodada 2 do crítico): cada assunto vira uma fachada com o objeto no
letreiro ou na vitrine, não um ícone de interface. Coordenadas locais: chão em y = 0, centro em x = 0, ~112 de largura.
Os mesmos desenhos servem para o mapa (mapa.py) e para os ícones mundo-NN (renderizar.py)."""
from bichos import P, T, E, K
from cena import R

CR = "#f6efdc"; CR2 = "#e8dcc0"; TE = "#c8664a"; TE2 = "#a6492a"; SA = "#8fb79a"; SA2 = "#3f6b4c"
OC = "#e9b06a"; OC2 = "#c98a3e"; MA = "#a8774f"; MA2 = "#7a5236"; VI = "#a9cfd3"; VI2 = "#7fb0b5"

def sombra(rx=58):
    return E(0, 1, rx, 6, "#3a2a1c", op=.18)

def paredes(x0, x1, topo, cor=CR, tijolo=True):
    f = [R(x0, topo, x1 - x0, -topo, cor, 2.8, rx=2)]
    if tijolo:  # reboco com a barra de baixo pintada
        f.append(R(x0 + 1.5, -12, x1 - x0 - 3, 10.5, CR2, None, rx=0, vol=False))
        f.append(T(f"M{x0} -12 H{x1}", K, 1.6, .6))
    return f

def telhado(x0, x1, y, alt, cor=TE, beiral=6):
    f = [P(f"M{x0-beiral} {y} L{(x0+x1)/2:.1f} {y-alt} L{x1+beiral} {y}Z", cor, 2.8)]
    n = int((x1 - x0) / 9)
    tr = " ".join(f"M{x0 - beiral + k * (x1 - x0 + 2 * beiral) / n:.1f} {y} L{(x0+x1)/2 + (k - n / 2) * 2.2:.1f} {y-alt+6:.1f}" for k in range(1, n))
    f.append(T(tr, TE2, 1.8, .7))
    return f

def porta(x, larg=18, alt=30, cor=SA2):
    return [R(x - larg / 2, -alt, larg, alt, cor, 2.4, rx=2), E(x + larg * .28, -alt * .48, 1.8, 1.8, OC, None)]

def janela(x, y, w, h, vidro=VI):
    return [R(x, y, w, h, vidro, 2.4, rx=1, vol=False), T(f"M{x+w/2:.1f} {y} V{y+h} M{x} {y+h/2:.1f} H{x+w}", MA2, 2)]

def toldo(x0, x1, y, alt, c1=TE, c2=CR):
    f = []
    n = 6; w = (x1 - x0) / n
    for k in range(n):
        xa = x0 + k * w
        f.append(P(f"M{xa:.1f} {y} H{xa+w:.1f} L{xa+w+1:.1f} {y+alt} Q{xa+w/2+.5:.1f} {y+alt+6} {xa+1:.1f} {y+alt}Z", c1 if k % 2 == 0 else c2, 2, vol=False))
    f.append(R(x0 - 2, y - 4, x1 - x0 + 4, 6, MA2, 2, rx=1, vol=False))
    return f

def placa(x, y, w, h, cor=CR):
    return [T(f"M{x-w*.3:.1f} {y-8} L{x-w*.3:.1f} {y} M{x+w*.3:.1f} {y-8} L{x+w*.3:.1f} {y}", MA2, 2.2), R(x - w / 2, y - h - 6, w, h, cor, 2.6, rx=3)]

# ---------------------------------------------------------------- objetos dos letreiros (pequenos, bem legíveis)
def monitor(x, y, s=1):
    return [R(x - 13 * s, y - 20 * s, 26 * s, 18 * s, "#e9dfc6", 2.2, rx=2), R(x - 10 * s, y - 17.5 * s, 20 * s, 12 * s, SA, None, rx=1, vol=False),
            T(f"M{x-6*s:.1f} {y-13*s:.1f} h9 M{x-6*s:.1f} {y-9*s:.1f} h12", CR, 1.8), P(f"M{x-5*s:.1f} {y} L{x-3*s:.1f} {y-2*s:.1f} H{x+3*s:.1f} L{x+5*s:.1f} {y}Z", "#d9cdb1", 1.8, vol=False)]

def envelope(x, y, w=26, h=17, cor=CR):
    return [R(x - w / 2, y - h, w, h, cor, 2.2, rx=1, vol=False), T(f"M{x-w/2} {y-h} L{x} {y-h*.4:.1f} L{x+w/2} {y-h}", K, 2)]

def chave(x, y, s=1, ang=0):
    return [{"svg": f'<g transform="translate({x} {y}) rotate({ang}) scale({s})"><circle cx="-12" cy="0" r="8" fill="{OC}" stroke="{K}" stroke-width="2.4"/><circle cx="-12" cy="0" r="3" fill="{CR}" stroke="{K}" stroke-width="1.6"/><path d="M-4 -2.5 H16 V2.5 H13 V7 H9 V2.5 H6 V6 H2 V2.5 H-4Z" fill="{OC}" stroke="{K}" stroke-width="2.2" stroke-linejoin="round"/></g>', "volume": False}]

def lupa(x, y, s=1):
    return [T(f"M{x+6*s:.1f} {y+6*s:.1f} L{x+15*s:.1f} {y+15*s:.1f}", MA2, 5 * s), E(x, y, 9 * s, 9 * s, VI, K, 2.4), T(f"M{x-5*s:.1f} {y-3*s:.1f} q2 -4 6 -4", CR, 2)]

def peixe(x, y, s=1, cor=SA):
    return [{"svg": f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 C-8 -7 6 -7 10 0 C6 7 -8 7 -14 0Z M10 0 L17 -6 L16 0 L17 6Z" fill="{cor}" stroke="{K}" stroke-width="2" stroke-linejoin="round"/><circle cx="-8" cy="-1" r="1.4" fill="{K}"/></g>', "volume": False}]

def anzol(x, y, s=1):
    return [T(f"M{x} {y-14*s:.1f} V{y+2*s:.1f} C{x} {y+9*s:.1f} {x-9*s:.1f} {y+9*s:.1f} {x-9*s:.1f} {y+2*s:.1f} L{x-6*s:.1f} {y+4*s:.1f}", K, 2.6),
            E(x, y - 15 * s, 2.4 * s, 2.4 * s, CR, K, 1.6)]

def robo(x, y, s=1):
    return [T(f"M{x} {y-24*s:.1f} V{y-30*s:.1f}", K, 2), E(x, y - 31 * s, 2.6 * s, 2.6 * s, TE, K, 1.4),
            R(x - 9 * s, y - 24 * s, 18 * s, 13 * s, "#c9c2b0", 2.2, rx=3), E(x - 4 * s, y - 18 * s, 2.2 * s, 2.2 * s, SA2), E(x + 4 * s, y - 18 * s, 2.2 * s, 2.2 * s, SA2),
            R(x - 11 * s, y - 10 * s, 22 * s, 10 * s, "#c9c2b0", 2.2, rx=2), T(f"M{x-4*s:.1f} {y-5*s:.1f} h8", K, 1.8)]

def nuvem(x, y, s=1, cor="#eef3ee"):
    return [{"svg": f'<g transform="translate({x} {y}) scale({s})"><path d="M-18 6 C-28 6 -28 -6 -19 -8 C-19 -20 -4 -24 3 -15 C9 -22 22 -18 21 -7 C30 -6 30 6 21 6Z" fill="{cor}" stroke="{K}" stroke-width="2.4" stroke-linejoin="round"/></g>', "volume": True}]

def livro_aberto(x, y, s=1):
    return [{"svg": f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -2 C-6 -7 -14 -8 -20 -6 V8 C-14 6 -6 7 0 11 C6 7 14 6 20 8 V-6 C14 -8 6 -7 0 -2Z" fill="{CR}" stroke="{K}" stroke-width="2.2" stroke-linejoin="round"/><path d="M0 -2 V11 M-15 -2 h9 M-15 3 h9 M6 -2 h9 M6 3 h9" fill="none" stroke="{TE2}" stroke-width="1.6"/></g>', "volume": False}]

def gaveteiro(x, y, w=22, h=30):
    f = [R(x - w / 2, y - h, w, h, OC, 2.4, rx=2)]
    for k in range(3):
        yy = y - h + 3 + k * (h - 4) / 3
        f.append(R(x - w / 2 + 3, yy, w - 6, (h - 4) / 3 - 2, "#f1c27d", 1.6, rx=1, vol=False))
        f.append(T(f"M{x-3} {yy+(h-4)/6-1:.1f} h6", K, 2))
    return f

def balanca(x, y, s=1):
    return [T(f"M{x} {y:.1f} V{y-16*s:.1f} M{x-12*s:.1f} {y-16*s:.1f} H{x+12*s:.1f}", K, 2.2),
            P(f"M{x-17*s:.1f} {y-10*s:.1f} Q{x-12*s:.1f} {y-3*s:.1f} {x-7*s:.1f} {y-10*s:.1f}Z", OC, 1.8, vol=False),
            P(f"M{x+7*s:.1f} {y-10*s:.1f} Q{x+12*s:.1f} {y-3*s:.1f} {x+17*s:.1f} {y-10*s:.1f}Z", OC, 1.8, vol=False),
            T(f"M{x-12*s:.1f} {y-16*s:.1f} L{x-16*s:.1f} {y-10*s:.1f} M{x-12*s:.1f} {y-16*s:.1f} L{x-8*s:.1f} {y-10*s:.1f} M{x+12*s:.1f} {y-16*s:.1f} L{x+8*s:.1f} {y-10*s:.1f} M{x+12*s:.1f} {y-16*s:.1f} L{x+16*s:.1f} {y-10*s:.1f}", K, 1.4),
            R(x - 6 * s, y - 1, 12 * s, 3, MA2, 1.6, rx=1, vol=False)]

def caderneta(x, y, s=1):
    return [R(x - 9 * s, y - 22 * s, 18 * s, 22 * s, SA, 2.2, rx=1, vol=False),
            T(f"M{x-5*s:.1f} {y-16*s:.1f} h10 M{x-5*s:.1f} {y-11*s:.1f} h10 M{x-5*s:.1f} {y-6*s:.1f} h10 M{x:.1f} {y-19*s:.1f} V{y-3*s:.1f}", CR, 1.6)]

def folha_lapis(x, y, s=1):
    return [{"svg": f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 -14 H5 L11 -8 V14 H-12Z" fill="{CR}" stroke="{K}" stroke-width="2.2" stroke-linejoin="round"/><path d="M-7 -6 h12 M-7 -1 h12 M-7 4 h9" fill="none" stroke="#8a6a50" stroke-width="1.6"/><path d="M6 16 L18 -6 L22 -4 L10 18 L5 19Z" fill="{OC}" stroke="{K}" stroke-width="1.8" stroke-linejoin="round"/></g>', "volume": False}]

def jornal(x, y, w, h, cor=CR, r=0):
    return [{"svg": f'<g transform="rotate({r} {x} {y})"><rect x="{x-w/2:.1f}" y="{y-h:.1f}" width="{w}" height="{h}" fill="{cor}" stroke="{K}" stroke-width="1.8"/><path d="M{x-w/2+3:.1f} {y-h+5:.1f} h{w-6:.1f} M{x-w/2+3:.1f} {y-h+10:.1f} h{w*.4:.1f} M{x-w/2+3:.1f} {y-h+14:.1f} h{w*.4:.1f}" stroke="#8a6a50" stroke-width="1.6" fill="none"/></g>', "volume": False}]

# ---------------------------------------------------------------- os prédios
def p01():  # telecentro e biblioteca: computador na janela grande, livro no letreiro
    f = [sombra()] + paredes(-52, 52, -58)
    f += telhado(-52, 52, -58, 30)
    f += [R(-44, -48, 52, 34, MA2, 2.6, rx=2), R(-41, -45, 46, 28, VI, None, rx=1, vol=False)] + monitor(-18, -19, 1.05)
    f += porta(30, 20, 34)
    f += placa(0, -88, 48, 26) + livro_aberto(0, -102, 1.05)
    return f

def p02():  # cartório / arquivo: frontão, duas colunas, gaveteiro na vitrine
    f = [sombra()] + paredes(-50, 50, -62, cor="#efe5cf")
    f += [P("M-58 -62 L0 -92 L58 -62Z", OC2, 2.8), P("M-44 -66 L0 -86 L44 -66Z", OC, None, vol=False), R(-58, -66, 116, 7, "#d9c49d", 2.4, rx=1, vol=False)]
    f += [R(-46, -58, 9, 46, CR, 2.2, rx=1), R(37, -58, 9, 46, CR, 2.2, rx=1)]
    f += porta(-14, 20, 36, MA2)
    f += [R(4, -50, 30, 38, VI, 2.4, rx=1, vol=False)] + gaveteiro(19, -14, 20, 30)
    return f

def p03():  # casa com antena: mastro alto com as ondas do sinal
    f = [sombra(52)] + paredes(-44, 44, -50)
    f += telhado(-44, 44, -50, 28, SA2)
    f += [T("M22 -66 V-112", K, 3), T("M14 -100 L22 -112 L30 -100 M16 -88 H28", K, 2.2),
          T("M10 -116 C14 -122 30 -122 34 -116 M4 -122 C12 -132 32 -132 40 -122", TE, 3.8)]
    f += janela(-34, -42, 24, 20) + porta(14, 18, 30, TE2)
    return f

def p04():  # agência dos Correios: fachada ocre, envelope no letreiro, caixa de correio na calçada
    f = [sombra()] + paredes(-48, 48, -60, cor=OC)
    f += [R(-54, -68, 108, 12, OC2, 2.8, rx=2)]
    f += [R(-36, -84, 72, 20, CR, 2.6, rx=3)] + envelope(0, -69, 30, 13)
    f += porta(-18, 22, 36, SA2) + janela(8, -48, 30, 24)
    f += [R(40, -30, 16, 16, TE, 2.4, rx=4), T("M43 -24 h10", K, 2.4), T("M48 -14 V0", K, 3)]
    return f

def p05():  # gráfica e papelaria: toldo sálvia, folha e lápis no letreiro, pilha de papel na vitrine
    f = [sombra()] + paredes(-50, 50, -66)
    f += [R(-54, -72, 108, 8, MA2, 2.4, rx=1, vol=False)]
    f += [R(-34, -96, 68, 24, CR, 2.6, rx=3)] + folha_lapis(-4, -84, .78)
    f += toldo(-50, 50, -60, 12, SA, CR)
    f += [R(-42, -40, 44, 28, VI, 2.4, rx=1, vol=False)]
    for k in range(4):
        f.append(R(-36 + (k % 2) * 3, -18 - k * 5, 30, 5, [CR, OC, CR, SA][k], 1.6, rx=0, vol=False))
    f += porta(30, 20, 36, TE2)
    return f

def p06():  # mercadinho: toldo listrado, balança e caderneta no balcão, caixotes de fruta
    f = [sombra()] + paredes(-50, 50, -64)
    f += [R(-36, -92, 72, 22, CR, 2.6, rx=3)] + balanca(-12, -73, .8) + caderneta(14, -73, .7)
    f += toldo(-54, 54, -64, 14, TE, CR)
    f += [R(-46, -26, 92, 6, MA, 2.4, rx=1)]
    for k, c in enumerate((OC, TE, SA)):
        x = -38 + k * 28
        f += [R(x, -20, 22, 16, MA, 2.2, rx=1)] + [E(x + 5 + j * 6, -21, 3.4, 3.4, c, K, 1.4) for j in range(3)]
    f += [R(-46, -44, 40, 16, VI, 2.2, rx=1, vol=False), R(8, -44, 36, 16, VI, 2.2, rx=1, vol=False)]
    return f

def p07():  # estação da nuvem: torre redonda com a nuvem no telhado
    f = [sombra(54)] + paredes(-46, 46, -54, cor="#eef1ea")
    f += [P("M-52 -54 C-40 -66 40 -66 52 -54Z", SA2, 2.8)]
    f += [T("M0 -64 V-76", K, 3)] + nuvem(0, -88, 1.3)
    f += [T("M-6 -92 V-80 M-12 -86 L-6 -92 L0 -86 M6 -80 V-92 M0 -86 L6 -80 L12 -86", SA2, 2.8)]
    f += porta(0, 20, 32, SA2) + janela(-38, -44, 22, 18) + janela(18, -44, 22, 18)
    return f

def p08():  # chaveiro: quiosque estreito com a chave gigante pendurada
    f = [sombra(46)] + paredes(-38, 34, -60, cor="#f1e7d2")
    f += telhado(-38, 34, -60, 22, TE)
    f += [T("M34 -56 H50 V-50", K, 2.6)] + chave(50, -38, 1.05, 90)
    f += [R(-30, -50, 40, 24, VI, 2.4, rx=1, vol=False)]
    for k in range(4):
        f.append(T(f"M{-24+k*9} -46 v6", K, 1.8))
        f += chave(-24 + k * 9, -34, .32, 90)
    f += porta(20, 18, 28, MA2)
    return f

def p09():  # posto de atendimento da prefeitura: bandeira, colunas, senha de atendimento no letreiro
    f = [sombra()] + paredes(-52, 52, -58, cor="#f3ead6")
    f += [R(-58, -66, 116, 10, TE2, 2.6, rx=1), P("M-30 -66 L0 -84 L30 -66Z", TE, 2.6)]
    f += [T("M44 -66 V-112", K, 2.6), P("M44 -112 C54 -114 60 -106 70 -108 V-94 C60 -92 54 -100 44 -98Z", SA, 2.2, vol=False)]
    for x in (-42, -24, 18, 36):
        f.append(R(x, -56, 7, 44, CR, 2, rx=1))
    f += porta(-3, 22, 38, SA2)
    f += [R(-12, -80, 18, 10, CR, 1.8, rx=1, vol=False), T("M-8 -75 h10", TE2, 2)]
    return f

def p10():  # banca de peixe: toldo, peixes pendurados, anzol no letreiro
    f = [sombra()]
    f += [R(-48, -60, 6, 60, MA2, 2.2, rx=1), R(42, -60, 6, 60, MA2, 2.2, rx=1)]
    f += [R(-50, -30, 100, 30, MA, 2.6, rx=2), T("M-50 -20 H50 M-50 -10 H50", MA2, 1.6, .6)]
    f += [R(-46, -36, 92, 7, CR, 2.2, rx=1, vol=False)] + peixe(-24, -40, .8, SA) + peixe(4, -40, .8, VI2) + peixe(30, -40, .8, SA)
    f += toldo(-54, 54, -72, 12, SA2, CR)
    for x in (-30, 0, 28):
        f += [T(f"M{x} -60 V-54", K, 1.6)] + peixe(x, -48, .55, VI2 if x else SA)
    f += [R(-30, -100, 60, 24, CR, 2.6, rx=3)] + peixe(-6, -88, .7, SA) + anzol(16, -88, .85)
    return f

def p11():  # banca de jornal: quiosque com jornais à mostra, lupa grande no letreiro
    f = [sombra(52)] + paredes(-44, 44, -64, cor=SA)
    f += [P("M-52 -64 L-40 -76 H40 L52 -64Z", SA2, 2.8)]
    f += [R(-36, -100, 72, 24, CR, 2.6, rx=3)] + lupa(-4, -90, .95) + jornal(18, -80, 14, 14, CR)
    f += [R(-38, -54, 76, 42, CR, 2.4, rx=1, vol=False)]
    for k in range(5):
        f += jornal(-30 + k * 15, -32, 13, 18, [CR, OC, "#f3d9a0", CR, OC][k], [-4, 3, -2, 4, -3][k])
    for k in range(4):
        f += jornal(-26 + k * 17, -14, 14, 14, [OC, CR, "#f3d9a0", CR][k], [2, -3, 4, -2][k])
    return f

def p12():  # oficina: portão de enrolar, robozinho de lata no letreiro
    f = [sombra()] + paredes(-52, 52, -58, cor="#ece4d4")
    f += [P("M-58 -58 L-58 -68 L58 -74 L58 -58Z", MA2, 2.8)]
    f += [R(-40, -46, 50, 46, "#c9c2b0", 2.6, rx=1)] + [T(f"M-40 {-40+k*7} H10", "#8f887a", 1.8) for k in range(6)]
    f += janela(20, -44, 24, 20) + [R(16, -18, 32, 6, MA, 2, rx=1, vol=False)]
    f += [R(-24, -110, 48, 34, CR, 2.6, rx=3)] + robo(0, -80, 1.05)
    f += [T("M-14 -76 V-70 M14 -76 V-72", MA2, 2.2)]
    return f

PREDIOS = {1: p01, 2: p02, 3: p03, 4: p04, 5: p05, 6: p06, 7: p07, 8: p08, 9: p09, 10: p10, 11: p11, 12: p12}
VIEWBOX_ICONE = (-64, -124, 128, 128)
