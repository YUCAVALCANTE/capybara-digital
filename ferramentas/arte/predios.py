"""Os 12 lugares de Igará como PRÉDIOS da vila (rodada 2 do crítico): cada assunto vira uma fachada com o objeto no
letreiro ou na vitrine, não um ícone de interface. Coordenadas locais: chão em y = 0, centro em x = 0, ~112 de largura.
Os mesmos desenhos servem para o mapa (mapa.py) e para os ícones mundo-NN (renderizar.py)."""
from bichos import P, T, E, K
from cena import R

CR = "#f6efdc"; CR2 = "#e8dcc0"; TE = "#c8664a"; TE2 = "#a6492a"; SA = "#8fb79a"; SA2 = "#3f6b4c"
OC = "#e9b06a"; OC2 = "#c98a3e"; MA = "#a8774f"; MA2 = "#7a5236"; VI = "#b4c9c4"; VI2 = "#8aa9a6"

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
def p01():  # telecentro e biblioteca: o computador enorme na janela, livro aberto no letreiro
    f = [sombra()] + paredes(-54, 54, -64)
    f += telhado(-54, 54, -64, 28)
    f += [R(-48, -58, 66, 48, MA2, 2.6, rx=2), R(-45, -55, 60, 42, VI, None, rx=1, vol=False)] + monitor(-15, -16, 1.6)
    f += porta(36, 20, 36)
    f += placa(0, -92, 50, 24) + livro_aberto(0, -104, 1.0)
    return f

def p02():  # arquivo: o prédio É um gaveteiro gigante, com uma gaveta aberta cheia de pastas
    f = [sombra()]
    f += [R(-46, -96, 92, 96, OC, 3, rx=4), R(-52, -104, 104, 10, OC2, 2.8, rx=2)]
    for k in range(3):
        y = -90 + k * 30
        f.append(R(-38, y, 76, 24, "#f1c27d", 2.4, rx=2, vol=False))
        f.append(R(-10, y + 9, 20, 6, MA2, 1.8, rx=3, vol=False))
    # a gaveta do meio puxada para fora, com pastas de cor espetadas
    f += [P("M-42 -62 L-30 -50 H48 L38 -62Z", "#f6d9a4", 2.4, vol=False)]
    for k, c in enumerate((SA, TE, CR, SA2)):
        f.append(P(f"M{-24+k*16} -54 L{-22+k*16} -76 H{-10+k*16} L{-8+k*16} -54Z", c, 2, vol=False))
    f += porta(30, 14, 22, MA2)
    return f

def p03():  # casa com antena: torre alta com as ondas do sinal bem grandes
    f = [sombra(52)] + paredes(-44, 44, -50)
    f += telhado(-44, 44, -50, 26, SA2)
    f += [T("M24 -64 V-104", K, 3.4), T("M14 -90 L24 -104 L34 -90 M17 -78 H31", K, 2.4), E(24, -106, 3.4, 3.4, TE, K, 1.8)]
    f += [T("M14 -110 C18 -118 30 -118 34 -110 M6 -114 C12 -128 36 -128 42 -114 M-2 -116 C6 -136 42 -136 50 -116", TE, 4)]
    f += janela(-34, -42, 26, 22) + porta(16, 18, 30, TE2)
    return f

def p04():  # agência dos Correios: fachada ocre e a caixa de correio grande na calçada, com uma carta entrando
    f = [sombra(60)] + paredes(-56, 24, -64, cor=OC)
    f += [R(-62, -72, 92, 12, OC2, 2.8, rx=2)]
    f += [R(-50, -96, 68, 22, CR, 2.6, rx=3)] + envelope(-16, -78, 34, 16)
    f += porta(-34, 22, 36, SA2) + janela(-10, -50, 26, 22)
    # a caixa de correio: arco no topo, boca, carta entrando, pé
    f += [T("M44 -14 V0", K, 4), P("M28 -14 V-56 C28 -72 60 -72 60 -56 V-14Z", TE, 3),
          R(32, -52, 24, 6, "#5a2a1a", 1.8, rx=2, vol=False), T("M30 -40 H58", TE2, 2, .8)]
    f += [{"svg": '<g transform="rotate(-12 44 -56)"><rect x="34" y="-70" width="20" height="14" fill="#f6efdc" stroke="#5a3a26" stroke-width="2"/><path d="M34 -70 L44 -62 L54 -70" fill="none" stroke="#5a3a26" stroke-width="1.8"/></g>', "volume": False}]
    return f

def p05():  # gráfica e papelaria: impressora grande na vitrine soltando folha, folha e lápis no letreiro
    f = [sombra()] + paredes(-52, 52, -66)
    f += [R(-56, -72, 112, 8, MA2, 2.4, rx=1, vol=False)]
    f += [R(-34, -98, 68, 26, CR, 2.6, rx=3)] + folha_lapis(-2, -85, .95)
    f += toldo(-52, 52, -62, 12, SA, CR)
    f += [R(-46, -44, 56, 34, VI, 2.4, rx=1, vol=False)]
    f += [R(-40, -30, 44, 16, "#d9cdb1", 2.2, rx=3), R(-34, -36, 32, 7, CR2, 1.8, rx=1, vol=False),
          P("M-32 -14 L-30 -4 H-4 L-6 -14Z", CR, 1.8, vol=False), T("M-26 -10 h14", "#8a6a50", 1.4), E(-2, -24, 2, 2, SA2)]
    f += porta(32, 20, 36, TE2)
    return f

def p06():  # mercadinho: toldo listrado, a balança grande no balcão e a caderneta pendurada
    f = [sombra()] + paredes(-52, 52, -64)
    f += [R(-36, -92, 72, 22, CR, 2.6, rx=3)] + caderneta(0, -73, .8)
    f += toldo(-56, 56, -64, 14, TE, CR)
    f += [R(-48, -24, 96, 7, MA, 2.4, rx=1)]
    f += balanca(-18, -24, 1.45)
    for k, c in enumerate((OC, TE)):
        x = 8 + k * 22
        f += [R(x, -16, 18, 14, MA, 2.2, rx=1)] + [E(x + 4 + j * 5, -17, 3, 3, c, K, 1.4) for j in range(3)]
    f += [R(4, -46, 40, 14, VI, 2.2, rx=1, vol=False)]
    return f

def p07():  # estação da nuvem: galpão de telhado curvo com uma nuvem grande de verdade pousada em cima
    f = [sombra(60)] + paredes(-56, 56, -40, cor="#eef1ea")
    f += [P("M-62 -40 C-50 -60 50 -60 62 -40Z", SA2, 2.8)]
    f += [T("M-26 -54 V-62 M26 -54 V-62", K, 2.6)] + nuvem(0, -82, 2.15)
    f += [T("M-10 -88 V-74 M-16 -82 L-10 -88 L-4 -82 M8 -74 V-88 M2 -80 L8 -74 L14 -80", SA2, 3)]
    f += porta(0, 22, 30, SA2) + janela(-46, -32, 24, 16) + janela(22, -32, 24, 16)
    return f

def p08():  # chaveiro: quiosque estreito e a chave enorme pendurada no braço de ferro, cadeado na vitrine
    f = [sombra(54)] + paredes(-50, 14, -60, cor="#f1e7d2")
    f += telhado(-50, 14, -60, 20, TE)
    f += [T("M14 -74 H40 V-66", K, 3)] + chave(40, -36, 1.9, 90)
    f += [R(-42, -50, 36, 26, VI, 2.4, rx=1, vol=False),
          T("M-30 -34 V-40 C-30 -48 -18 -48 -18 -40 V-34", K, 2.6), R(-34, -36, 20, 14, OC, 2.2, rx=2), E(-24, -29, 1.8, 2.4, K)]
    f += porta(2, 16, 28, MA2)
    return f

def p09():  # posto da prefeitura: bandeira, colunas e o totem de senha de atendimento na porta
    f = [sombra()] + paredes(-52, 52, -58, cor="#f3ead6")
    f += [R(-58, -66, 116, 10, TE2, 2.6, rx=1), P("M-30 -66 L0 -86 L30 -66Z", TE, 2.6)]
    f += [T("M-46 -66 V-112", K, 2.6), P("M-46 -112 C-36 -114 -30 -106 -20 -108 V-94 C-30 -92 -36 -100 -46 -98Z", SA, 2.2, vol=False)]
    for x in (-42, -26):
        f.append(R(x, -56, 7, 44, CR, 2, rx=1))
    f += porta(-6, 22, 38, SA2)
    # o totem: corpo alto com tela e a fita do papelzinho de senha saindo
    f += [R(22, -54, 22, 54, SA2, 2.6, rx=4), R(26, -48, 14, 12, VI, 1.8, rx=1, vol=False),
          R(27, -30, 12, 3, K, None, rx=1, vol=False), P("M28 -28 H38 L37 -16 L33 -18 L29 -16Z", CR, 1.8, vol=False),
          T("M30 -24 h6", TE2, 1.6)]
    return f

def p10():  # golpes: banca de feira com o bilhete premiado falso (estrela grande, sem texto) e o orelhão tocando
    f = [sombra()]
    f += [R(-50, -60, 6, 60, MA2, 2.2, rx=1), R(10, -60, 6, 60, MA2, 2.2, rx=1)]
    f += [R(-52, -30, 70, 30, MA, 2.6, rx=2), T("M-52 -20 H18 M-52 -10 H18", MA2, 1.6, .6)]
    f += toldo(-56, 22, -72, 12, TE, CR)
    # o bilhete premiado pendurado torto no toldo: canhoto picotado, borda dentada e a estrela grande no meio
    f += [T("M-44 -72 L-42 -84 M8 -72 L6 -88", MA2, 2)]
    f += [{"svg": '<g transform="rotate(-6 -17 -100)">'
                  '<path d="M-56 -118 H22 V-110 A4 4 0 0 0 22 -102 V-94 A4 4 0 0 0 22 -86 V-80 H-56 V-86 A4 4 0 0 0 -56 -94 V-102 A4 4 0 0 0 -56 -110Z" fill="#f3d9a0" stroke="#5a3a26" stroke-width="2.6" stroke-linejoin="round"/>'
                  '</g>', "volume": True},
          {"svg": '<g transform="rotate(-6 -17 -100)"><path d="M6 -116 V-82" fill="none" stroke="#c98a3e" stroke-width="2" stroke-dasharray="3 3"/>'
                  '<path d="M-52 -114 H2 V-84 H-52Z" fill="none" stroke="#c98a3e" stroke-width="1.6" stroke-dasharray="4 3"/></g>', "volume": False},
          {"svg": '<g transform="rotate(-6 -17 -100)"><path d="M-25 -116 L-20.5 -105 L-9 -104.5 L-18 -97.5 L-15 -86 L-25 -92.5 L-35 -86 L-32 -97.5 L-41 -104.5 L-29.5 -105Z" fill="#c8664a" stroke="#5a3a26" stroke-width="2.2" stroke-linejoin="round"/></g>', "volume": False},
          {"svg": '<g transform="rotate(-6 -17 -100)"><circle cx="14" cy="-99" r="4" fill="#c8664a" stroke="#5a3a26" stroke-width="1.6"/></g>', "volume": False}]
    f += [T("M-64 -122 l-6 -5 M-60 -128 l-2 -8 M28 -122 l7 -4", TE2, 2.2)]   # o bilhete "brilha" (chamariz)
    # orelhão terracota com o fone pendurado e as ondas do toque
    f += [T("M40 -2 V-56", K, 3), P("M24 -58 C24 -84 56 -84 56 -58 Z", TE, 2.6), R(33, -54, 14, 20, CR2, 2, rx=2, vol=False),
          T("M36 -48 h8 M36 -43 h8 M36 -38 h8", MA2, 1.4), T("M47 -40 C52 -30 50 -22 44 -18", K, 1.8),
          R(39, -20, 10, 6, K, None, rx=2, vol=False), T("M56 -66 C59 -63 59 -59 56 -56 M58 -72 C63 -67 63 -58 58 -53", TE2, 2.2)]
    return f

def p11():  # banca de jornal: jornais à mostra e a lupa enorme no letreiro (checar a notícia)
    f = [sombra(52)] + paredes(-46, 46, -62, cor=SA)
    f += [P("M-54 -62 L-42 -74 H42 L54 -62Z", SA2, 2.8)]
    f += [R(-40, -112, 80, 34, CR, 2.6, rx=3)] + jornal(16, -84, 18, 20, CR, 6) + lupa(-8, -98, 1.45)
    f += [R(-40, -54, 80, 42, CR, 2.4, rx=1, vol=False)]
    for k in range(5):
        f += jornal(-32 + k * 16, -32, 14, 18, [CR, OC, "#f3d9a0", CR, OC][k], [-4, 3, -2, 4, -3][k])
    for k in range(4):
        f += jornal(-26 + k * 17, -14, 14, 14, [OC, CR, "#f3d9a0", CR][k], [2, -3, 4, -2][k])
    return f

def p12():  # IA: balcão de atendimento da biblioteca; no letreiro, uma tela de conversa (balões de pergunta e resposta)
    f = [sombra(60)] + paredes(-56, 56, -64, cor="#e9e4cf")
    f += [P("M-62 -64 L-50 -76 H50 L62 -64Z", SA2, 2.8), R(-62, -66, 124, 5, MA2, 2, rx=1, vol=False)]
    # letreiro: a tela de conversa num suporte
    f += [T("M-14 -76 V-82 M14 -76 V-82", MA2, 2.4), R(-34, -120, 68, 40, "#e9dfc6", 2.6, rx=5), R(-30, -116, 60, 32, "#fbfaf4", 1.6, rx=3, vol=False),
          P("M-26 -112 H2 A3 3 0 0 1 5 -109 V-103 A3 3 0 0 1 2 -100 H-18 L-23 -96 L-22 -100 H-26 A3 3 0 0 1 -29 -103 V-109 A3 3 0 0 1 -26 -112Z", "#f2d6c9", 1.8, vol=False),
          T("M-23 -106 h20", TE2, 1.8),
          P("M-4 -99 H24 A3 3 0 0 1 27 -96 V-91 A3 3 0 0 1 24 -88 H20 L21 -84 L16 -88 H-4 A3 3 0 0 1 -7 -91 V-96 A3 3 0 0 1 -4 -99Z", SA, 1.8, vol=False),
          T("M-1 -94 h21", SA2, 1.8)]
    # vitrine: as estantes de livros da biblioteca lá dentro
    f += [R(-50, -54, 54, 42, VI, 2.4, rx=1, vol=False)]
    for k, y in enumerate((-50, -36, -22)):
        f += [R(-48, y + 10, 50, 2.5, MA2, None, rx=0, vol=False)]
        f += [R(-46 + j * 6, y + (j % 3), 5, 10 - (j % 3), [TE, OC, SA2, CR, TE2, SA, OC2, MA][(j + k) % 8], 1.2, rx=0.5, vol=False) for j in range(8)]
    # o balcão de atendimento na entrada, com a tela pequena e a pilha de livros
    f += porta(30, 20, 40, SA2)
    f += [R(-54, -14, 64, 14, MA, 2.4, rx=2), R(-56, -17, 68, 5, MA2, 2, rx=1, vol=False)]
    f += [R(-40, -31, 18, 13, "#e9dfc6", 2, rx=2), R(-37, -28.5, 12, 8, "#fbfaf4", None, rx=1, vol=False),
          T("M-36 -26 h6 M-32 -23 h6", TE2, 1.4), R(-33, -18, 4, 2, K, None, rx=0, vol=False)]
    f += [R(-8, -22, 14, 5, TE, 1.6, rx=1, vol=False), R(-6, -26, 12, 4, OC, 1.6, rx=1, vol=False)]
    return f

PREDIOS = {1: p01, 2: p02, 3: p03, 4: p04, 5: p05, 6: p06, 7: p07, 8: p08, 9: p09, 10: p10, 11: p11, 12: p12}
VIEWBOX_ICONE = (-64, -124, 128, 128)
