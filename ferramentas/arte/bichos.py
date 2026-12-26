"""Os três bichos de Igará (refeitos na rodada 2 do crítico: anatomia de cada espécie e guache com pincelada), em formas simples que o material.py pinta em guache e lápis de cor.

- Capybara: capivara (Hydrochoerus hydrochaeris), a mesma da ementa (aprovada): corpo de barril, sem cauda à vista,
  focinho rombudo e alto, orelha pequena, patas curtas; mexerica na cabeça e lenço sálvia.
- Seu Tonho: preguiça-de-três-dedos (Bradypus variegatus): cara clara com a máscara escura que sai dos olhos para
  trás, nariz escuro, "sorriso" natural, três garras compridas e curvas em cada mão; boné terracota e óculos redondos.
- Jaci: tamanduá-bandeira (Myrmecophaga tridactyla): focinho tubular comprido, olho e orelha pequenos, faixa preta
  diagonal com borda clara do peito ao meio das costas, pata da frente clara com pulseira preta, anda sobre os
  nós dos dedos com as garras dobradas, cauda em bandeira de pelos compridos; óculos de bibliotecária.
Cada função devolve (formas, viewbox), com os pés em y = 0.
"""
K = "#5a3a26"

def P(d, fill, sw=2.6, stroke=K, vol=True, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ""
    return {"svg": f'<path d="{d}" fill="{fill}"{s}{extra}/>', "volume": vol}

def T(d, stroke=K, sw=2.6, op=None):
    o = f' opacity="{op}"' if op else ""
    return {"svg": f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{o}/>', "volume": False}

def E(cx, cy, rx, ry, fill, stroke=None, sw=2.4, vol=False, op=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    o = f' opacity="{op}"' if op else ""
    return {"svg": f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s}{o}/>', "volume": vol}

def G(formas, transform):
    """Aplica um transform SVG a um grupo de formas."""
    return [{"svg": f'<g transform="{transform}">{f["svg"]}</g>', "volume": f["volume"]} for f in formas]

def sombra_chao(cx, rx, ry=11):
    return {"svg": f'<ellipse cx="{cx}" cy="2" rx="{rx}" ry="{ry}" fill="#3a2a1c" opacity=".2"/>', "volume": False}

def garra(x, y, ang, comp, larg=4.5, cor="#2e2119"):
    d = f"M0 {-larg} C{comp*.5:.1f} {-larg-2:.1f} {comp*.92:.1f} {-larg*0.2:.1f} {comp:.1f} {larg+3:.1f} C{comp*.7:.1f} {larg*0.6:.1f} {comp*.4:.1f} {larg:.1f} 0 {larg}Z"
    return {"svg": f'<g transform="translate({x} {y}) rotate({ang})"><path d="{d}" fill="{cor}" stroke="{K}" stroke-width="1.6" stroke-linejoin="round"/></g>', "volume": False}


# ------------------------------------------------------------------ geometria à mão
import math, random

def _catmull(pts, passos=10):
    """Suaviza uma lista de pontos (x, y, ...) com Catmull-Rom; os valores extras (largura) são interpolados também."""
    out = []
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[max(0, i - 1)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(n - 1, i + 2)]
        for k in range(passos):
            t = k / passos; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3)
                             for a, b, c, d in zip(p0, p1, p2, p3)))
    out.append(tuple(pts[-1]))
    return out

def _d(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"

def tubo(pontos, pelo=0.0, seed=1, ponta=True):
    """Membro como tubo: pontos = [(x, y, largura), ...] na linha do meio. Devolve o 'd' do contorno.
    pelo > 0 deixa a borda com tufos (pelagem comprida)."""
    rnd = random.Random(seed)
    c = _catmull(pontos, 8)
    esq, dir_ = [], []
    for i, (x, y, w) in enumerate(c):
        xa, ya = c[max(0, i - 1)][:2]; xb, yb = c[min(len(c) - 1, i + 1)][:2]
        dx, dy = xb - xa, yb - ya; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        t1 = w / 2 + (pelo * (0.4 + 0.6 * rnd.random()) if pelo and i % 3 == 1 else 0)
        t2 = w / 2 + (pelo * (0.4 + 0.6 * rnd.random()) if pelo and i % 3 == 2 else 0)
        esq.append((x + nx * t1, y + ny * t1)); dir_.append((x - nx * t2, y - ny * t2))
    # pontas arredondadas: meia volta para fora, de um lado ao outro
    def tampa(cx, cy, w, ang0):
        return [(cx + math.cos(ang0 - math.pi * k / 8) * w / 2, cy + math.sin(ang0 - math.pi * k / 8) * w / 2) for k in range(1, 8)]
    def ang_n(i):
        xa, ya = c[max(0, i - 1)][:2]; xb, yb = c[min(len(c) - 1, i + 1)][:2]
        return math.atan2(xb - xa, -(yb - ya))  # ângulo da normal (-dy, dx)
    x1, y1, w1 = c[-1]; xa, ya, wa = c[0]
    an1 = ang_n(len(c) - 1); an0 = ang_n(0)
    pts = esq + (tampa(x1, y1, w1, an1) if ponta else []) + dir_[::-1] + (tampa(xa, ya, wa, an0 + math.pi) if ponta else [])
    return _d(pts)

def peludo(pontos, amp=8, cada=2, seed=3, passos=6):
    """Contorno fechado suave (pontos de controle) com a borda em tufos de pelo apontando para fora."""
    rnd = random.Random(seed)
    c = _catmull(list(pontos) + [pontos[0], pontos[1]], passos)[passos:-passos] if len(pontos) > 3 else list(pontos)
    cx = sum(p[0] for p in c) / len(c); cy = sum(p[1] for p in c) / len(c)
    out = []
    for i, (x, y) in enumerate(c):
        if amp and i % cada == 0:
            xa, ya = c[i - 1]; xb, yb = c[(i + 1) % len(c)]
            dx, dy = xb - xa, yb - ya; L = math.hypot(dx, dy) or 1
            nx, ny = dy / L, -dx / L
            if (x - cx) * nx + (y - cy) * ny < 0:
                nx, ny = -nx, -ny
            a = amp * (0.5 + 0.7 * rnd.random())
            out.append((x + nx * a + dx / L * a * 0.5, y + ny * a + dy / L * a * 0.5))
        else:
            out.append((x, y))
    return _d(out)

def pelos(clip_d, caixa, n, comp, ang, cor, sw=2.0, var=25, seed=5, op=None, curva=0.25):
    """Muitos riscos curtos de lápis (pelagem), presos dentro de clip_d. caixa = (x0, y0, x1, y1); ang em graus (direção do pelo)."""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = caixa
    dd = []
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1)
        a = math.radians(ang + rnd.uniform(-var, var)); L = comp * rnd.uniform(.6, 1.25)
        ex, ey = x + math.cos(a) * L, y + math.sin(a) * L
        mx, my = (x + ex) / 2 - math.sin(a) * L * curva, (y + ey) / 2 + math.cos(a) * L * curva
        dd.append(f"M{x:.1f} {y:.1f} Q{mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}")
    cid = f"cl{seed}{n}{abs(hash(clip_d)) % 99991}"
    o = f' opacity="{op}"' if op else ""
    svg = (f'<defs><clipPath id="{cid}"><path d="{clip_d}"/></clipPath></defs>'
           f'<g clip-path="url(#{cid})"><path d="{" ".join(dd)}" fill="none" stroke="{cor}" stroke-width="{sw}" stroke-linecap="round"{o}/></g>')
    return {"svg": svg, "volume": False, "lapis": True}

def Gl(formas, transform):
    """Como G, mas mantém as marcas (lapis, pincel) de cada forma."""
    out = []
    for f in formas:
        g = dict(f); g["svg"] = f'<g transform="{transform}">{f["svg"]}</g>'; out.append(g)
    return out


# ------------------------------------------------------------------ Capybara (Hydrochoerus hydrochaeris)
# corpo de barril com a garupa mais alta que a cernelha, sem cauda à vista; cabeça grande e quadrada, focinho alto
# e rombudo com as narinas em cima; olhos e orelhas altos (bicho de água: só eles ficam de fora); patas curtas,
# 4 dedos na frente e 3 atrás, com membrana e unhas escuras. Mexerica na cabeça e lenço sálvia (marca dela).
CAPY = "#a8774f"; CAPY_CL = "#c4956a"; CAPY_ESC = "#7a5236"; CAPY_LONGE = "#6e4a30"; UNHA = "#2e2119"

def pe_capy(x, y, dedos, comp, alt, cor, seed=1):
    """Pé apoiado no chão (y = chão), apontando para a esquerda: almofada curta, dedos com membrana e unha escura."""
    f = []
    d = (f"M{x+4} {y-alt} C{x-comp*.4:.1f} {y-alt-1:.1f} {x-comp*.85:.1f} {y-alt*.7:.1f} {x-comp:.1f} {y-alt*.25:.1f} "
         f"C{x-comp-1:.1f} {y} {x-comp*.8:.1f} {y+1:.1f} {x-comp*.5:.1f} {y} L{x+6} {y} C{x+9} {y-alt*.5:.1f} {x+8} {y-alt+2:.1f} {x+4} {y-alt}Z")
    f.append(P(d, cor, 2.2, vol=False))
    for k in range(dedos):
        t = k / max(1, dedos - 1)
        ux = x - comp * (0.98 - 0.22 * t); uy = y - 1.5 - alt * 0.45 * t
        f.append(P(f"M{ux+4:.1f} {uy-4:.1f} c-5 0 -8 2 -8 5 c3 1 6 0 8 -1Z", UNHA, 1.2, vol=False))
    f.append(T(f"M{x-comp*.55:.1f} {y-alt*.85:.1f} l-3 {alt*.6:.1f} M{x-comp*.75:.1f} {y-alt*.65:.1f} l-3 {alt*.5:.1f}", CAPY_ESC, 1.6, .8))
    return f

CAB_D = None

def _capy_cabeca(expr="neutra", mex=0):
    """Cabeça com o pescoço em (0, 0), olhando para a esquerda; o pescoço entra no corpo. A mexerica vai junto."""
    cab_d = ("M40 -58 C30 -62 20 -60 0 -60 C-20 -62 -40 -63 -60 -62 C-90 -60 -112 -58 -122 -50 C-130 -44 -132 -30 -131 -10 "
             "C-130 10 -126 26 -114 32 C-90 40 -50 40 -24 36 C0 34 24 30 40 30 C60 20 60 -40 40 -58Z")
    f = []
    f.append(P("M-6 -54 C-10 -70 6 -76 14 -66 C17 -60 12 -52 4 -50Z", CAPY_LONGE, 2.2))
    global CAB_D
    CAB_D = cab_d
    f.append(P("M-131 -18 C-130 -40 -124 -52 -104 -56 C-96 -40 -96 -6 -98 18 C-104 30 -112 33 -118 31 C-128 22 -131 6 -131 -18Z", "#9a6a44", None, vol=False))
    f.append(pelos(cab_d, (-130, -64, 44, 38), 90, 9, 175, CAPY_ESC, 1.5, 18, seed=11, op=.5))
    f.append(P("M-90 -58 C-60 -64 -20 -60 10 -50 C-20 -54 -60 -54 -92 -50Z", CAPY_CL, None, vol=False))
    # contorno de lápis só onde a cabeça tem borda (no pescoço ela se funde ao corpo)
    f.append(T("M-20 -63 C-36 -64 -50 -63 -60 -62 C-90 -60 -112 -58 -122 -50 C-130 -44 -132 -30 -131 -10 C-130 10 -126 26 -114 32 C-90 40 -50 40 -24 36 C-8 35 4 33 14 31", K, 3))
    f.append(T("M-124 -46 C-120 -51 -113 -51 -110 -46", "#2a1c14", 3.2))          # narina em cima do focinho
    f.append(T("M-58 -6 C-50 8 -48 22 -54 34", CAPY_ESC, 2, .55))                  # linha da bochecha (masseter)
    f.append(P("M-20 -56 C-16 -70 0 -72 4 -60 C2 -52 -8 -50 -16 -51Z", CAPY, 2.4))  # orelha deste lado
    f.append(P("M-14 -58 C-11 -65 -4 -65 -2 -60 C-5 -56 -9 -55 -13 -56Z", "#7a4a36", None, vol=False))
    f.append(E(-80, 8, 11, 6, "#e2826a", op=.45))
    if expr == "feliz":
        f += [T("M-79 -38 C-75 -48 -61 -48 -57 -38", "#2a1c14", 4.4),
              P("M-128 18 C-120 30 -106 30 -100 20 C-108 24 -120 24 -128 18Z", "#7a4a36", 2.2, vol=False),
              T("M-100 20 C-94 16 -90 12 -88 6", K, 2.6), E(-80, 6, 14, 8, "#e2826a", op=.5)]
    elif expr == "pensa":
        f += [E(-66, -38, 6.5, 7.5, "#2a1c14"), E(-66, -43, 2.3, 2.3, "#fff"),
              T("M-80 -53 C-74 -59 -62 -59 -56 -53", K, 3),
              T("M-127 22 C-120 21 -112 21 -106 23", K, 2.6)]
    else:
        f += [E(-68, -38, 6.5, 7.5, "#2a1c14"), E(-70, -41, 2.3, 2.3, "#fff"),
              T("M-128 20 C-121 26 -111 25 -105 20", K, 2.6)]
    f += Gl(_mexerica(mex), "translate(-56 -60)")
    return f

def _mexerica(rot=0):
    f = [P("M-20 2 C-30 -30 10 -42 22 -18 C28 -4 16 6 0 4Z", "#ef8a2e"),
         T("M3 -30 C4 -36 6 -40 9 -43", K, 3),
         P("M7 -40 C12 -52 26 -56 36 -48 C28 -42 18 -38 7 -40Z", "#7fa58a", 2, vol=False),
         T("M-10 -14 C-8 -20 -2 -24 4 -25", "#f6b26b", 2.6, .9)]
    return Gl(f, f"rotate({rot})") if rot else f

def _unir(f, corpo_d, tr, corpo_tr=""):
    """Corpo e cabeça numa mancha só de guache (o pescoço não tem costura); o contorno já foi riscado antes."""
    m = {"svg": f'<g fill="{CAPY}"><g transform="{corpo_tr}"><path d="{corpo_d}"/></g><g transform="{tr}"><path d="{CAB_D}"/></g></g>', "volume": True}
    return [m if x == "UNIAO" else x for x in f]

def lenco(x, y, rot=0):
    """Lenço sálvia amarrado no pescoço: a faixa que dá a volta e a ponta em triângulo caindo no peito, com o nó."""
    f = [P("M-26 -40 C-14 -30 -2 -6 -6 20 L14 22 C20 -8 8 -36 -10 -50Z", "#8fb79a", 2.6),
         P("M-8 4 C-24 18 -30 38 -24 58 C-12 46 0 34 10 18Z", "#7fa58a", 2.4),
         E(2, 10, 9, 8, "#7fa58a", K, 2.2),
         T("M-14 -30 l9 6 M-6 -14 l9 4 M-20 24 l8 4 M-22 40 l8 2", "#3f6b4c", 2.4)]
    return Gl(f, f"translate({x} {y}) rotate({rot})")

def capybara(pose="corpo"):
    """Em pé: corpo de barril baixo (patas curtas e grossas quase escondidas no pelo), cabeça colada aos ombros."""
    f = [sombra_chao(-10, 165, 12)]
    if pose == "pensa":
        return _capy_sentada(f)
    DY = 12  # o corpo desce: a pata visível fica uns 35% mais curta
    up = f"translate(0 {DY})"
    corpo_d = ("M-96 -140 C-94 -174 -50 -186 0 -190 C56 -196 108 -216 142 -200 C172 -184 174 -132 162 -100 "
               "C152 -72 126 -52 96 -46 C52 -36 -8 -36 -46 -44 C-84 -52 -100 -92 -96 -140Z")
    erguida = pose == "feliz"
    # patas do outro lado (escuras, atrás)
    f += [P(tubo([(-44, -70, 36), (-40, -30, 31), (-38, -6, 28)]), CAPY_LONGE, 2.4)] + pe_capy(-28, 0, 4, 26, 14, CAPY_LONGE)
    f += [P(tubo([(130, -80, 44), (134, -40, 34), (138, -6, 28)]), CAPY_LONGE, 2.4)] + pe_capy(152, 0, 3, 34, 14, CAPY_LONGE)
    # pata da frente deste lado: nasce de dentro do corpo (o corpo cobre o alto dela, sem junta à vista)
    if not erguida:
        f.append(P(tubo([(-64, -76, 46), (-60, -36, 36), (-60, -6, 30)]), CAPY, 2.6))
        f += pe_capy(-50, 0, 4, 30, 15, CAPY)
    f.append(T(corpo_d, K, 6) | {"svg": f'<g transform="{up}">{T(corpo_d, K, 6)["svg"]}</g>'})
    f.append("UNIAO")
    f += Gl([P("M-60 -168 C-20 -180 40 -186 96 -204 C120 -210 140 -204 146 -194 C110 -194 40 -176 -40 -158Z", CAPY_CL, None, vol=False),
             pelos(corpo_d, (-100, -210, 170, -36), 280, 14, 168, CAPY_ESC, 1.8, 18, seed=21, op=.6),
             pelos(corpo_d, (-90, -218, 165, -150), 60, 12, 172, "#d8b48a", 1.6, 15, seed=22, op=.7),
             T("M-50 -44 C0 -36 60 -38 96 -46", CAPY_ESC, 2.2, .6)], up)
    # coxa traseira: massa redonda fundida à garupa (sem contorno fechado), só a borda de trás riscada
    coxa = "M64 -150 C100 -172 152 -154 158 -110 C158 -80 146 -60 136 -48 C134 -40 134 -30 134 -18 L104 -18 C104 -30 98 -42 86 -56 C64 -86 52 -126 64 -150Z"
    f += Gl([P(coxa, CAPY, None),
             pelos(coxa, (52, -170, 160, -18), 70, 12, 110, CAPY_ESC, 1.7, 20, seed=23, op=.6),
             T("M100 -168 C134 -164 158 -142 158 -110 C158 -80 146 -60 136 -48 C134 -40 134 -30 134 -18", K, 2.8),
             T("M86 -56 C72 -74 62 -96 60 -118", CAPY_ESC, 2.2, .55)], up)
    f += pe_capy(126, 0, 3, 40, 16, CAPY)
    if erguida:
        f.append(P(tubo([(-70, -70, 36), (-88, -48, 27), (-112, -44, 22)]), CAPY, 2.6))
        f.append(P("M-112 -54 C-126 -56 -134 -48 -130 -38 C-124 -32 -114 -34 -108 -38Z", CAPY, 2.2))
        for k in range(4):
            f.append(P(f"M{-128+k*1.5:.1f} {-50+k*4:.1f} c-6 0 -8 3 -7 6 c3 0 6 -2 7 -4Z", UNHA, 1.4, vol=False))
    tr = f"translate(-80 {-126+DY}) rotate(12)" if erguida else f"translate(-80 {-118+DY})"
    cab = Gl(_capy_cabeca("feliz" if erguida else "neutra", -14 if erguida else 0), tr)
    f = _unir(f, corpo_d, tr, up) + cab
    f += lenco(-74, -100 + DY, 8 if erguida else 0)
    return f, (-240, -280, 410, 300)

def _capy_sentada(f):
    """Pensando: sentada nas ancas como um cachorro, patas da frente retas, cabeça erguida olhando a mexerica."""
    corpo_d = ("M-44 -170 C-20 -190 26 -184 58 -156 C96 -124 138 -88 144 -46 C148 -16 130 0 98 0 L0 0 "
               "C-28 -4 -42 -24 -46 -64 C-50 -110 -60 -150 -44 -170Z")
    f += [P(tubo([(-4, -110, 28), (-4, -56, 22), (-4, -6, 20)]), CAPY_LONGE, 2.4)] + pe_capy(8, 0, 4, 26, 13, CAPY_LONGE)
    f.append(T(corpo_d, K, 6))
    f.append("UNIAO")
    f.append(pelos(corpo_d, (-60, -195, 150, 0), 240, 14, 120, CAPY_ESC, 1.8, 18, seed=31, op=.6))
    f.append(P("M-34 -170 C0 -184 34 -170 60 -150 C30 -164 0 -170 -30 -162Z", CAPY_CL, None, vol=False))
    coxa = "M36 -104 C80 -122 130 -92 138 -50 C142 -20 124 -4 96 -4 L36 -4 C20 -22 16 -60 36 -104Z"
    f.append(P(coxa, CAPY, None))   # a coxa é a própria garupa: sem contorno fechado, só a sombra da dobra
    f.append(T("M40 -100 C26 -72 26 -34 42 -8", CAPY_ESC, 2.4, .5))
    f.append(pelos(coxa, (16, -126, 142, -4), 60, 12, 115, CAPY_ESC, 1.7, 20, seed=32, op=.6))
    f += pe_capy(64, 0, 3, 46, 15, CAPY)
    f.append(P(tubo([(-32, -116, 32), (-34, -64, 25), (-36, -6, 22)]), CAPY, 2.6))
    f += pe_capy(-22, 0, 4, 28, 14, CAPY)
    tr = "translate(-30 -160) rotate(-16)"
    cab = Gl(_capy_cabeca("pensa", 10), tr)
    f = _unir(f, corpo_d, tr) + cab
    f += lenco(-34, -138, -18)
    return f, (-240, -280, 410, 300)


def capybara_cabeca():
    """Cabeça e ombros, virada para a direita e olhando para cima: a Capybara sentada na barra de botões do celular."""
    om = "M-96 120 C-100 40 -60 -6 -6 -14 C50 -20 96 20 100 80 L100 130 L-96 130Z"
    tr = "translate(6 -6) scale(-1 1) rotate(16)"
    _capy_cabeca("neutra")  # define CAB_D
    f = [T(om, K, 6),
         {"svg": f'<g fill="{CAPY}"><path d="{om}"/><g transform="{tr}"><path d="{CAB_D}"/></g></g>', "volume": True},
         pelos(om, (-100, -20, 100, 130), 120, 13, 100, CAPY_ESC, 1.8, 20, seed=41, op=.6),
         P("M-60 10 C-30 -4 20 -6 60 10 C20 2 -30 4 -60 16Z", CAPY_CL, None, vol=False)]
    f += Gl(_capy_cabeca("neutra"), tr)
    f += Gl(lenco(0, 0, 0), "translate(46 18) scale(-1 1)")
    return f, (-110, -150, 260, 260)


# ------------------------------------------------------------------ Seu Tonho (Bradypus variegatus)
# preguiça-de-três-dedos sentada num banquinho de madeira, curvada sobre o celular: braços muito mais compridos que
# as pernas, três garras longas e curvas em cada mão e em cada pé, corpo esguio de pelo comprido e desgrenhado,
# cara clara com a máscara escura que sai dos olhos para trás, nariz escuro e o "sorriso" natural da espécie.
# Boné terracota e óculos redondos (a marca dele).
PELO = "#9a8870"; PELO_CL = "#bcab8b"; PELO_ESC = "#6f5d48"; BRACO = "#a08d72"; ESCURO = "#4b3626"; CARA = "#efe3c6"
MAD = "#a8774f"; MAD2 = "#7a5236"

def banquinho():
    f = []
    for x0, x1 in ((-58, -74), (58, 74)):
        f.append(P(tubo([(x0, -124, 14), (x1, -4, 12)], ponta=False), MAD2, 2.4))
    f.append(P(tubo([(-66, -54, 9), (66, -54, 9)], ponta=False), MAD2, 2.2, vol=False))
    f.append(P("M-82 -132 C-82 -144 82 -144 82 -132 L80 -116 C80 -106 -80 -106 -80 -116Z", MAD, 2.8))
    f.append(T("M-70 -126 C-30 -132 30 -132 70 -126", "#c4956a", 2.4, .8))
    return f

def _tonho_cabeca(feliz=False, cy=-338):
    dy = cy + 338
    r = 62
    pts = [(math.cos(a) * (r + 4) , math.sin(a) * (r - 2) - 338 + dy) for a in [k * math.pi / 8 for k in range(16)]]
    c = [P(peludo(pts, 7, 1, seed=41, passos=3), "#a39077", 3)]
    c.append(pelos(peludo(pts, 0, 1, seed=41, passos=3), (-70, -406 + dy, 70, -270 + dy), 40, 12, 90, PELO_ESC, 1.6, 50, seed=42, op=.6))
    cara = f"M-50 {-340+dy} C-50 {-372+dy} -26 {-384+dy} 0 {-384+dy} C26 {-384+dy} 50 {-372+dy} 50 {-340+dy} C50 {-312+dy} 28 {-292+dy} 0 {-292+dy} C-28 {-292+dy} -50 {-312+dy} -50 {-340+dy}Z"
    c.append(P(cara, CARA, None, vol=False))
    for s in (-1, 1):
        c.append(P(f"M{-10*s} {-346+dy} C{-14*s} {-358+dy} {-28*s} {-362+dy} {-40*s} {-360+dy} C{-52*s} {-358+dy} {-62*s} {-352+dy} {-66*s} {-344+dy} "
                   f"C{-54*s} {-340+dy} {-42*s} {-334+dy} {-30*s} {-332+dy} C{-18*s} {-332+dy} {-8*s} {-336+dy} {-10*s} {-346+dy}Z", ESCURO, None, vol=False))
    c += [E(0, -322 + dy, 9, 6.5, "#2a1c14"), E(-3, -324 + dy, 2.4, 1.6, "#7a6650")]
    if feliz:
        c += [T(f"M-31 {-346+dy} C-27 {-352+dy} -19 {-352+dy} -15 {-346+dy}", "#f3efe4", 3.2),
              T(f"M15 {-346+dy} C19 {-352+dy} 27 {-352+dy} 31 {-346+dy}", "#f3efe4", 3.2),
              T(f"M-15 {-309+dy} C-7 {-299+dy} 7 {-299+dy} 15 {-309+dy}", ESCURO, 3.2)]
    else:
        c += [E(-23, -346 + dy, 6, 6.5, "#140d09"), E(-25, -349 + dy, 2, 2, "#fff"), E(23, -346 + dy, 6, 6.5, "#140d09"), E(21, -349 + dy, 2, 2, "#fff"),
              T(f"M-13 {-309+dy} C-5 {-302+dy} 5 {-302+dy} 13 {-309+dy}", ESCURO, 3)]
    c += [{"svg": f'<circle cx="-24" cy="{-346+dy}" r="15" fill="#ffffff" fill-opacity=".12" stroke="#5a3a26" stroke-width="2.8"/>', "volume": False},
          {"svg": f'<circle cx="24" cy="{-346+dy}" r="15" fill="#ffffff" fill-opacity=".12" stroke="#5a3a26" stroke-width="2.8"/>', "volume": False},
          T(f"M-9 {-348+dy} C-4 {-353+dy} 4 {-353+dy} 9 {-348+dy} M-39 {-349+dy} L-62 {-354+dy} M39 {-349+dy} L62 {-354+dy}", K, 2.6)]
    c += [P(f"M-58 {-382+dy} C-58 {-430+dy} 58 {-430+dy} 58 {-382+dy} C34 {-388+dy} -34 {-388+dy} -58 {-382+dy}Z", "#c8664a", 3),
          T(f"M0 {-424+dy} V{-386+dy} M-30 {-418+dy} C-36 {-406+dy} -38 {-394+dy} -38 {-384+dy} M30 {-418+dy} C36 {-406+dy} 38 {-394+dy} 38 {-384+dy}", "#a6492a", 2.2),
          E(0, -425 + dy, 6, 3.5, "#a6492a", K, 2),
          P(f"M-56 {-384+dy} C-34 {-372+dy} 34 {-372+dy} 56 {-384+dy} C42 {-394+dy} -42 {-394+dy} -56 {-384+dy}Z", "#a6492a", 2.6, vol=False)]
    return c

def tonho(pose="corpo", mao=(-176, -222)):
    feliz = pose == "feliz"
    f = [sombra_chao(0, 100, 11)] + banquinho()
    # sentado de verdade: coxas deitadas sobre o assento, joelhos abertos na borda do banco, canelas descendo
    # e as três garras dos pés enganchadas na travessa do banquinho
    for s in (-1, 1):
        coxa = tubo([(26 * s, -150, 44), (58 * s, -142, 38), (84 * s, -134, 32)], pelo=5, seed=50 + s)
        f.append(P(coxa, PELO, 2.6))
        f.append(pelos(coxa, (20 * s - 40, -170, 20 * s + 80, -110), 22, 10, 20 * s + 90, PELO_ESC, 1.6, 20, seed=52 + s, op=.55))
        canela = tubo([(84 * s, -132, 30), (88 * s, -100, 25), (78 * s, -66, 22)], pelo=5, seed=54 + s)
        f.append(P(canela, PELO, 2.6))
        f.append(pelos(canela, (60 * s - 30, -136, 60 * s + 50, -60), 14, 9, 95, PELO_ESC, 1.5, 15, seed=56 + s, op=.55))
        for k, a in enumerate((-20, 0, 20)):
            f.append(garra(76 * s + (k - 1) * 7 * s, -60, 90 - 30 * s + a, 22, 3.4))
    # tronco esguio e curvado (ombros caídos para a frente), pelo comprido
    tronco = [(-42, -300), (-56, -262), (-64, -210), (-64, -164), (-56, -136), (0, -126), (56, -136), (64, -164), (64, -210), (56, -262), (42, -300), (0, -312)]
    td = peludo(tronco, 9, 2, seed=61)
    f.append(P(td, PELO, 3))
    f.append(P(peludo([(-30, -282), (-38, -230), (-34, -170), (0, -150), (34, -170), (38, -230), (30, -282), (0, -292)], 6, 2, seed=62), PELO_CL, None, vol=False))
    f.append(pelos(td, (-80, -312, 80, -126), 150, 18, 95, PELO_ESC, 1.7, 22, seed=63, op=.65))
    f.append(pelos(td, (-60, -300, 60, -150), 50, 14, 90, "#d9ccb0", 1.5, 18, seed=64, op=.7))
    # celular
    cel = [P("M-24 -246 C-24 -254 -18 -258 -12 -258 H12 C18 -258 24 -254 24 -246 V-178 C24 -172 18 -168 12 -168 H-12 C-18 -168 -24 -172 -24 -178Z", "#3f6b4c", 2.8, vol=False),
           P("M-16 -248 H16 V-184 H-16Z", "#d6e4d6", None, vol=False), T("M-9 -232 H9 M-9 -220 H5 M-9 -208 H9", "#3f6b4c", 3)]
    # braço esquerdo (de quem olha): desce pelo lado até o cotovelo, abaixo da cintura, e volta para segurar o celular
    be = tubo([(-44, -294, 38), (-72, -256, 34), (-88, -200, 30), (-86, -160, 28), (-62, -164, 25), (-36, -196, 22)], pelo=6, seed=71)
    if feliz:
        # o celular fica na mão esquerda, apoiado no colo; a direita acena lá no alto
        f += Gl(cel, "translate(-10 18) rotate(-8)")
        f.append(P(be, BRACO, 2.8))
        f.append(pelos(be, (-110, -300, -20, -150), 50, 13, 100, PELO_ESC, 1.6, 30, seed=72, op=.6))
        f += [garra(-40, -190, -40, 30, 4.6), garra(-36, -180, -18, 31, 4.6), garra(-34, -170, 4, 29, 4.6)]
        bd = tubo([(50, -294, 40), (88, -318, 36), (118, -360, 32), (132, -404, 28), (136, -428, 24)], pelo=6, seed=73)
        f.append(P(bd, BRACO, 2.8))
        f.append(pelos(bd, (40, -440, 150, -280), 46, 13, -60, PELO_ESC, 1.6, 30, seed=74, op=.6))
        f += [garra(128, -432, -112, 34, 5), garra(136, -436, -88, 36, 5), garra(144, -432, -64, 34, 5)]
    elif pose == "tela":
        # no telecentro: o braço comprido vai até o mouse, na mesa ao lado; o outro descansa no colo
        hx, hy = mao
        sx, sy = -44, -294
        mx, my = (sx + hx) / 2, (sy + hy) / 2 + 46   # o cotovelo cede um pouco: braço comprido e pesado
        bt = tubo([(sx, sy, 38), ((sx + mx) / 2, (sy + my) / 2 + 6, 34), (mx, my, 30), ((mx + hx) / 2, (my + hy) / 2, 27), (hx, hy, 24)], pelo=6, seed=71)
        f.append(P(bt, BRACO, 2.8))
        f.append(pelos(bt, (min(hx, sx) - 20, min(hy, sy) - 30, max(hx, sx) + 20, my + 30), 54, 13, 100, PELO_ESC, 1.6, 25, seed=72, op=.6))
        ang = math.degrees(math.atan2(hy - my, hx - mx))
        f += [garra(hx, hy - 6, ang - 30, 26, 4.2), garra(hx - 2, hy + 2, ang + 5, 27, 4.2), garra(hx, hy + 10, ang + 35, 25, 4.2)]
        bd = tubo([(44, -294, 38), (74, -252, 34), (84, -200, 30), (70, -164, 27), (36, -158, 24)], pelo=6, seed=73)
        f.append(P(bd, BRACO, 2.8))
        f.append(pelos(bd, (20, -300, 100, -150), 46, 13, 80, PELO_ESC, 1.6, 30, seed=74, op=.6))
        f += [garra(30, -166, 170, 26, 4.2), garra(30, -156, 186, 26, 4.2), garra(32, -146, 200, 24, 4.2)]
    else:
        f.append(P(be, BRACO, 2.8))
        f.append(pelos(be, (-110, -300, -20, -150), 50, 13, 100, PELO_ESC, 1.6, 30, seed=72, op=.6))
        bd = tubo([(44, -294, 38), (72, -256, 34), (88, -200, 30), (86, -160, 28), (62, -164, 25), (36, -196, 22)], pelo=6, seed=73)
        f.append(P(bd, BRACO, 2.8))
        f.append(pelos(bd, (20, -300, 110, -150), 50, 13, 80, PELO_ESC, 1.6, 30, seed=74, op=.6))
        f += cel
        # garras abraçando as bordas do celular
        f += [garra(-34, -214, -14, 32, 4.6), garra(-36, -201, 2, 32, 4.6), garra(-36, -188, 18, 30, 4.6)]
        f += [garra(34, -214, 194, 32, 4.6), garra(36, -201, 178, 32, 4.6), garra(36, -188, 162, 30, 4.6)]
    f += _tonho_cabeca(feliz, -334)
    return f, (-170, -470, 340, 486)


# ------------------------------------------------------------------ Jaci (Myrmecophaga tridactyla)
# tamanduá-bandeira: cabeça pequena que vira um focinho tubular comprido; olho e orelha miúdos; ombros e patas da
# frente muito fortes, claras, com a pulseira preta; anda sobre os nós dos dedos com as garras grandes dobradas para
# dentro; patas de trás escuras, que pisam com a sola; faixa preta orlada de branco do peito ao meio das costas;
# cauda em bandeira, de pelos compridos, carregada alta. Óculos de bibliotecária com a correntinha.
JC = "#8d7860"; JC_CL = "#b3a184"; JC_ESC = "#5f4b39"; PATA = "#ddd2bb"; PATA_LONGE = "#bfb39b"; TRAS = "#4a3a2c"; PRETO = "#221813"; BORDA = "#efe8d6"

CAB_J = "M34 -20 C20 -36 -6 -42 -30 -38 C-50 -34 -64 -26 -80 -18 C-120 -4 -170 12 -210 22 C-220 25 -222 36 -212 38 C-170 38 -120 32 -80 28 C-56 26 -36 30 -14 30 C10 30 30 22 40 10 C46 0 44 -12 34 -20Z"
CAB_J_CONT = "M14 -34 C0 -40 -14 -40 -30 -38 C-50 -34 -64 -26 -80 -18 C-120 -4 -170 12 -210 22 C-220 25 -222 36 -212 38 C-170 38 -120 32 -80 28 C-56 26 -36 30 -14 30 C0 30 10 28 18 26"

def _jaci_cabeca(feliz=False, grande=False):
    """Cabeça com a junta do pescoço em (0, 0); o focinho aponta para a esquerda. grande=True: olho e orelha
    maiores, para o retrato pequeno se reconhecer a 40 px."""
    c = [pelos(CAB_J, (-210, -40, 46, 44), 70, 10, 172, JC_ESC, 1.5, 10, seed=81, op=.55),
         P("M-70 -22 C-110 -8 -160 8 -206 24 C-160 14 -110 2 -68 -12Z", JC_CL, None, vol=False),
         T(CAB_J_CONT, K, 3),
         E(-214, 31, 3.6, 4, "#2a1c14"),
         T("M-200 36 C-170 36 -130 32 -96 30", JC_ESC, 2, .6),
         (P("M-8 -34 C-18 -58 8 -68 18 -48 C20 -40 14 -32 4 -30Z", JC_ESC, 2.6, vol=False) if grande else
          P("M-4 -36 C-10 -50 6 -56 12 -44 C14 -38 10 -32 4 -32Z", JC, 2.2, vol=False))]       # orelha miúda e redonda
    if feliz:
        c += [T("M-53 -14 C-49 -20 -41 -20 -37 -14", "#140d09", 3),
              T("M-216 36 C-230 42 -238 54 -234 66 C-232 72 -226 70 -228 64", "#d97a7a", 3.4)]   # a língua comprida
    else:
        c += ([E(-45, -12, 10, 10.5, "#140d09"), E(-48, -16, 3.4, 3.4, "#fff"), T("M-58 -26 C-50 -32 -38 -32 -30 -26", "#f3ead8", 3, .9)] if grande else
              [E(-45, -12, 4.2, 4.6, "#140d09"), E(-46, -14, 1.4, 1.4, "#fff")])
    c += [{"svg": '<circle cx="-47" cy="-11" r="11" fill="#ffffff" fill-opacity=".14" stroke="#5a3a26" stroke-width="2.6"/>', "volume": False},
          T("M-36 -13 L-6 -24 M-58 -9 C-63 -6 -67 -2 -69 4", K, 2.2)]
    return c

def _cauda():
    """Cauda em bandeira: uma silhueta só, borda de cima lisa e a de baixo com o pelo comprido caindo em franja contínua."""
    cima = [(120, -150), (170, -178), (230, -190), (290, -186), (334, -172), (348, -154)]
    baixo = [(348, -154), (342, -128), (322, -106), (292, -92), (258, -86), (222, -90), (190, -100), (160, -114), (136, -130)]
    pc = _catmull_xy(cima); pb = _catmull_xy(baixo)
    rnd = random.Random(93)
    # franja: a borda de baixo ondula pouco, com pontas de mecha curtas e macias (nada de lóbulos)
    pb = [(x + rnd.uniform(-2, 2), y + (5 if k % 3 == 1 else 0) + rnd.uniform(-1.5, 1.5)) for k, (x, y) in enumerate(pb)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pc + pb) + "Z"
    f = [P(d, JC_ESC, 3)]
    # pelos compridos caindo para baixo e para trás, mais densos na franja
    f.append(pelos(d, (120, -195, 348, -84), 130, 30, 100, "#3f3026", 1.8, 14, seed=91, op=.8))
    f.append(pelos(d, (150, -130, 344, -84), 60, 22, 105, "#2e2219", 1.7, 10, seed=94, op=.75))
    f.append(pelos(d, (140, -200, 330, -160), 40, 24, 20, "#8a7660", 1.6, 12, seed=92, op=.65))
    return f

def _catmull_xy(pts):
    return [(x, y) for x, y in _catmull(pts, 6)]

def jaci(pose="corpo"):
    if pose == "retrato":
        return _jaci_retrato()
    feliz = pose == "feliz"
    f = [sombra_chao(10, 240, 12)]
    cauda = _cauda()
    f += Gl(cauda, "rotate(-7 124 -140)") if feliz else cauda
    # pernas do outro lado
    f.append(P(tubo([(150, -110, 36), (158, -60, 28), (160, -10, 24)]), "#3a2d22", 2.4))
    f.append(P("M176 -2 C176 -14 154 -16 140 -12 C130 -8 130 2 140 2Z", "#3a2d22", 2.2, vol=False))
    f.append(P(tubo([(-38, -124, 54), (-40, -84, 42), (-40, -50, 30), (-39, -28, 26)]), PATA_LONGE, 2.4))
    f.append(P("M-54 -54 C-46 -49 -34 -49 -26 -54 L-26 -40 C-34 -36 -46 -36 -54 -40Z", "#332820", None, vol=False))
    f += _mao_jaci(-40, 0, PATA_LONGE)
    # pata da frente deste lado: entra por baixo do corpo (sem tampa à vista no ombro)
    pf = tubo([(-72, -124, 62), (-74, -88, 48), (-75, -54, 34), (-74, -30, 28)])   # antebraço musculoso que afina no punho
    f.append(P(pf, PATA, 2.8))
    f.append(pelos(pf, (-108, -150, -40, -24), 40, 10, 95, "#b8ab92", 1.5, 15, seed=86, op=.7))
    f.append(T("M-58 -110 C-56 -90 -60 -70 -64 -56", "#b8ab92", 2.4, .8))
    f.append(P("M-91 -58 C-80 -52 -68 -52 -58 -58 L-58 -42 C-68 -37 -80 -37 -91 -42Z", PRETO, None, vol=False))
    f += _mao_jaci(-74, 0, PATA)
    corpo = ("M-110 -124 C-106 -160 -70 -190 -20 -194 C40 -194 100 -174 140 -160 C172 -148 178 -112 162 -90 "
             "C144 -68 100 -66 60 -68 L-50 -72 C-90 -76 -112 -96 -110 -124Z")
    f.append(T(corpo, K, 6))
    tr = "translate(-108 -140) rotate(-5)" if feliz else "translate(-108 -138)"
    f.append({"svg": f'<g fill="{JC}"><path d="{corpo}"/><g transform="{tr}"><path d="{CAB_J}"/></g></g>', "volume": True})
    f.append(pelos(corpo, (-110, -200, 180, -66), 230, 14, 175, JC_ESC, 1.7, 14, seed=83, op=.6))
    f.append(pelos(corpo, (-100, -200, 170, -120), 90, 10, 170, "#cdbfa4", 1.5, 14, seed=84, op=.7))
    # perna de trás deste lado: escura, pisa com a sola
    coxa = "M110 -146 C146 -156 172 -126 164 -96 C158 -74 150 -56 148 -40 L146 -10 L118 -10 C120 -40 112 -70 100 -96 C92 -116 94 -138 110 -146Z"
    f.append(P(coxa, TRAS, 2.8))
    f.append(pelos(coxa, (90, -160, 172, -10), 40, 12, 100, "#2e241b", 1.6, 18, seed=85, op=.7))
    f.append(P("M152 -2 C154 -16 132 -20 112 -16 C98 -12 96 2 108 2Z", TRAS, 2.4))
    for k in range(3):
        f.append(P(f"M{101+k*4} {-6+k*2} c-6 0 -9 2 -9 5 c4 1 7 0 9 -1Z", "#1a120d", 1.2, vol=False))
    # faixa preta com borda clara: do peito sobe pelo ombro até o meio das costas, afinando
    f.append(P("M-112 -112 C-96 -116 -78 -132 -56 -152 C-26 -178 20 -194 86 -186 L72 -180 C14 -184 -28 -168 -54 -144 C-76 -124 -96 -106 -110 -100Z", BORDA, None, vol=False))
    f.append(P("M-110 -102 C-96 -106 -76 -124 -54 -144 C-28 -168 14 -184 72 -180 C30 -168 -6 -150 -34 -124 C-58 -100 -82 -86 -104 -84 C-112 -88 -114 -96 -110 -102Z", PRETO, None, vol=False))
    f.append(P("M-104 -84 C-82 -86 -58 -100 -34 -124 C-6 -150 30 -168 72 -180 C40 -164 8 -144 -20 -118 C-44 -96 -70 -78 -96 -74Z", BORDA, None, vol=False))
    f += Gl(_jaci_cabeca(feliz), tr)
    return f, (-340, -230, 690, 248)

def _mao_jaci(x, y, cor):
    """Mão do tamanduá apoiada nos nós dos dedos: punho fechado mais largo que o pulso; as duas garras grandes ficam
    DOBRADAS para dentro, curvas, coladas na lateral do punho com a ponta voltada para o pulso (vê-se o gancho, não uma
    cunha escura no chão)."""
    f = [P(f"M{x-16} {y-34} C{x-26} {y-22} {x-28} {y-6} {x-20} {y} L{x+14} {y} C{x+22} {y-6} {x+20} {y-24} {x+14} {y-34}Z", cor, 2.6),
         T(f"M{x-16} {y-6} C{x-10} {y-2} {x-2} {y-2} {x+6} {y-6} M{x-20} {y-16} C{x-14} {y-12} {x-6} {y-12} {x+2} {y-15}", "#9e917a", 2, .9)]
    for k, (dx, L, esp) in enumerate(((0, 30, 5.5), (9, 24, 4.5))):
        bx = x - 14 + dx; by = y - 6 - k * 3
        # gancho: nasce embaixo, na frente do punho, e sobe curvo pela lateral até a ponta, perto do pulso
        d = (f"M{bx-esp:.1f} {by:.1f} C{bx-esp-4:.1f} {by-L*.5:.1f} {bx+L*.25:.1f} {by-L*.95:.1f} {bx+L*.55:.1f} {by-L:.1f} "
             f"C{bx+L*.2:.1f} {by-L*.7:.1f} {bx+esp*.3:.1f} {by-L*.4:.1f} {bx+esp:.1f} {by:.1f}Z")
        f.append(P(d, "#5a4636", 1.8, vol=False))
        f.append(T(f"M{bx-esp+2:.1f} {by-4:.1f} C{bx-esp:.1f} {by-L*.45:.1f} {bx+L*.2:.1f} {by-L*.85:.1f} {bx+L*.45:.1f} {by-L*.93:.1f}", "#a8957c", 1.4, .9))
    return f

def _jaci_retrato():
    """Retrato de perfil (o perfil é o que identifica o tamanduá-bandeira): focinho tubular inteiro atravessando o
    círculo, olho e orelha grandes, e o ombro com a faixa preta orlada de branco, com contraste forte."""
    f = []
    om = "M30 -40 C70 -60 130 -40 150 10 C160 50 160 100 150 150 L10 150 C20 100 0 40 30 -40Z"
    f.append(T(om, K, 6))
    tr = "translate(66 6) rotate(-8) scale(.74)"
    f.append({"svg": f'<g fill="{JC}"><path d="{om}"/><g transform="{tr}"><path d="{CAB_J}"/></g></g>', "volume": True})
    f.append(pelos(om, (0, -60, 160, 150), 90, 10, 120, JC_ESC, 1.5, 14, seed=87, op=.6))
    f.append(P("M6 150 C26 86 66 40 160 4 L160 28 C82 58 48 100 34 150Z", "#fbf6ea", None, vol=False))
    f.append(P("M34 150 C48 100 82 58 160 28 L160 74 C110 90 84 116 72 150Z", PRETO, None, vol=False))
    f.append(P("M72 150 C84 116 110 90 160 74 L160 92 C122 104 102 126 94 150Z", "#fbf6ea", None, vol=False))
    f += Gl(_jaci_cabeca(False, grande=True), tr)
    return f, (-116, -96, 236, 236)


# ------------------------------------------------------------------ retrato redondo
def retrato_de(quem):
    """Recorte do rosto para o retrato redondo (viewbox em unidades do bicho); a Jaci tem um desenho próprio."""
    return {"capybara": (-246, -246, 218, 218), "tonho": (-104, -444, 208, 208), "jaci": None}[quem]
