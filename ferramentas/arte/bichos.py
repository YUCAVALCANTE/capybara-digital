"""Os três bichos de Igará, em formas simples que o material.py pinta em guache e lápis de cor.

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


# ------------------------------------------------------------------ Capybara
def capybara(pose="corpo"):
    f = [sombra_chao(-20, 160, 12)]
    # pernas de trás (do outro lado, mais escuras)
    f += [P("M-76 -60 V-6 C-76 2 -48 2 -48 -6 V-60Z", "#6e4a30"), P("M78 -60 V-6 C78 2 106 2 106 -6 V-60Z", "#6e4a30")]
    # corpo de barril
    f += [P("M-100 -110 C-96 -160 -40 -186 30 -184 C100 -182 150 -150 152 -100 C154 -60 130 -40 90 -36 L-60 -36 C-96 -40 -104 -70 -100 -110Z", "#a8774f", 3)]
    f += [P("M-60 -160 C-20 -178 40 -178 90 -164 C40 -166 -10 -160 -50 -146Z", "#c4956a", None, vol=False)]
    for x, y in [(-30, -120), (0, -132), (30, -118), (60, -134), (90, -112), (120, -126), (-10, -90), (50, -84), (100, -80), (12, -156), (76, -150)]:
        f.append(T(f"M{x} {y} q6 -8 4 -16", "#7a5236", 2.2, .75))
    # patas da frente (deste lado), com os dedos
    f += [P("M-62 -80 C-60 -98 -26 -98 -21 -78 C-18 -62 -25 -50 -25 -38 V-6 C-25 2 -55 2 -55 -6 V-38 C-57 -52 -64 -64 -62 -80Z", "#96683f"),
          T("M-46 -2 V-8 M-36 -2 V-8", K, 2),
          P("M84 -74 C82 -106 114 -120 136 -102 C150 -88 142 -62 128 -48 C126 -44 127 -40 127 -34 V-6 C127 2 97 2 97 -6 V-36 C90 -46 85 -58 84 -74Z", "#96683f"),
          T("M106 -2 V-8 M116 -2 V-8", K, 2)]
    # lenço sálvia
    f += [P("M-96 -162 C-80 -150 -74 -124 -82 -100 L-64 -96 C-54 -124 -60 -154 -78 -170Z", "#8fb79a"),
          P("M-76 -104 L-92 -70 L-74 -74 L-62 -96Z", "#7fa58a", 2.4),
          T("M-84 -150 l10 8 M-78 -132 l10 6 M-76 -114 l10 4", "#3f6b4c", 2.6)]
    cab = [P("M-96 -198 C-98 -184 -92 -176 -84 -176 C-80 -186 -84 -198 -90 -204Z", "#6e4a30", 2.4),
           P("M-78 -150 C-80 -186 -104 -206 -144 -206 C-176 -206 -200 -196 -212 -176 C-218 -164 -218 -142 -212 -128 C-204 -112 -184 -106 -160 -106 C-128 -106 -100 -110 -88 -118 C-80 -126 -76 -138 -78 -150Z", "#a8774f", 3),
           P("M-122 -200 C-152 -204 -178 -198 -194 -186 C-170 -190 -146 -190 -126 -186Z", "#c4956a", None, vol=False),
           P("M-212 -176 C-218 -164 -218 -142 -212 -128 C-204 -114 -190 -110 -178 -112 C-188 -130 -192 -156 -190 -184 C-198 -184 -206 -182 -212 -176Z", "#c4956a", None, vol=False),
           T("M-210 -170 C-206 -176 -198 -176 -196 -170", K, 4),
           T("M-112 -128 C-108 -144 -108 -160 -114 -172", "#7a5236", 2.4, .7),
           E(-160, -142, 12, 7, "#e2826a", op=.5)]
    if pose == "feliz":
        cab += [T("M-142 -176 C-138 -184 -128 -184 -124 -176", "#2a1c14", 3.6),
                T("M-213 -134 C-204 -122 -190 -124 -184 -134", K, 3.2)]
        rot = "rotate(7 -88 -128)"
        laranja_rot = "rotate(-10 -130 -220)"
    elif pose == "pensa":
        cab += [E(-133, -180, 7, 8, "#2a1c14"), E(-133, -184, 2.4, 2.4, "#fff"),
                T("M-146 -192 C-140 -197 -128 -197 -122 -190", K, 3),
                T("M-210 -131 C-203 -130 -196 -130 -190 -132", K, 3)]
        rot = "rotate(-5 -88 -128)"
        laranja_rot = "rotate(6 -130 -220)"
    else:
        cab += [E(-134, -176, 7, 8, "#2a1c14"), E(-136, -179, 2.4, 2.4, "#fff"),
                T("M-144 -186 C-140 -191 -128 -191 -124 -185", K, 3),
                T("M-212 -132 C-204 -126 -194 -128 -188 -134", K, 3)]
        rot = ""
        laranja_rot = ""
    laranja = [P("M-150 -206 C-160 -236 -126 -248 -112 -226 C-104 -212 -118 -200 -134 -202Z", "#ef8a2e"),
               T("M-131 -236 C-130 -242 -128 -246 -125 -249", K, 3),
               P("M-127 -246 C-122 -258 -108 -262 -98 -254 C-106 -248 -116 -244 -127 -246Z", "#7fa58a", 2, vol=False)]
    if laranja_rot:
        laranja = G(laranja, laranja_rot)
    cab += laranja
    if rot:
        cab = G(cab, rot)
    f += cab
    return f, (-240, -280, 410, 300)


# ------------------------------------------------------------------ Seu Tonho
PELO = "#9a8870"; PELO2 = "#b4a286"; ESCURO = "#4b3626"; CARA = "#efe3c6"

def _tonho_cabeca(feliz=False):
    c = [P("M-80 -360 C-84 -420 -40 -446 0 -446 C40 -446 84 -420 80 -360 C78 -318 44 -294 0 -294 C-44 -294 -78 -318 -80 -360Z", "#a39077", 3),
         # franja de pelo em volta da cara
         T("M-74 -340 l-8 6 M-78 -362 l-9 2 M74 -340 l8 6 M78 -362 l9 2 M-60 -312 l-6 8 M60 -312 l6 8", "#7a6650", 2.4),
         P("M-60 -352 C-60 -386 -30 -398 0 -398 C30 -398 60 -386 60 -352 C60 -322 34 -306 0 -306 C-34 -306 -60 -322 -60 -352Z", CARA, None, vol=False),
         # a máscara: faixa escura que sai do olho para trás, típica do Bradypus
         P("M-14 -356 C-18 -368 -32 -374 -46 -372 C-58 -370 -68 -364 -72 -356 C-60 -352 -48 -344 -36 -342 C-24 -342 -12 -346 -14 -356Z", ESCURO, None, vol=False),
         P("M14 -356 C18 -368 32 -374 46 -372 C58 -370 68 -364 72 -356 C60 -352 48 -344 36 -342 C24 -342 12 -346 14 -356Z", ESCURO, None, vol=False),
         E(0, -334, 10, 7, "#2a1c14"), E(-3, -336, 2.6, 1.8, "#7a6650")]
    if feliz:
        c += [T("M-36 -356 C-32 -362 -24 -362 -20 -356", "#f3efe4", 3.2), T("M20 -356 C24 -362 32 -362 36 -356", "#f3efe4", 3.2),
              T("M-16 -320 C-8 -310 8 -310 16 -320", ESCURO, 3.2)]
    else:
        c += [E(-28, -357, 6.5, 7, "#140d09"), E(-30, -360, 2.2, 2.2, "#fff"), E(28, -357, 6.5, 7, "#140d09"), E(26, -360, 2.2, 2.2, "#fff"),
              T("M-14 -320 C-6 -313 6 -313 14 -320", ESCURO, 3)]
    # óculos redondos de aro fino
    c += [E(-29, -357, 17, 17, "#ffffff", K, 2.6, op=None)]
    c[-1] = {"svg": '<circle cx="-29" cy="-357" r="17" fill="#ffffff" fill-opacity=".12" stroke="#5a3a26" stroke-width="2.8"/>', "volume": False}
    c += [{"svg": '<circle cx="29" cy="-357" r="17" fill="#ffffff" fill-opacity=".12" stroke="#5a3a26" stroke-width="2.8"/>', "volume": False},
          T("M-12 -359 C-6 -365 6 -365 12 -359 M-46 -360 L-70 -366 M46 -360 L70 -366", K, 2.6)]
    # boné terracota, aba para a frente
    c += [P("M-70 -398 C-70 -452 70 -452 70 -398 C40 -404 -40 -404 -70 -398Z", "#c8664a", 3),
          T("M0 -446 V-402 M-36 -438 C-44 -424 -46 -410 -46 -400 M36 -438 C44 -424 46 -410 46 -400", "#a6492a", 2.2),
          E(0, -447, 7, 4, "#a6492a", K, 2),
          P("M-66 -400 C-40 -386 40 -386 66 -400 C50 -412 -50 -412 -66 -400Z", "#a6492a", 2.6, vol=False)]
    return c

def tonho(pose="corpo"):
    f = [sombra_chao(0, 110, 12)]
    # pés curtos com três garras
    for s in (-1, 1):
        f.append(P(f"M{-30*s} -70 C{-50*s} -66 {-78*s} -50 {-80*s} -20 C{-80*s} -4 {-60*s} 0 {-40*s} -2 C{-24*s} -4 {-20*s} -30 {-22*s} -60Z", "#8a7860"))
        for k, a in enumerate((-8, 6, 20)):
            x = -64 * s + k * 12 * s
            f.append(garra(x, -6, 90 - a * s if s > 0 else 90 + a, 18, 3.6))
    # corpo em pera, pelo comprido
    f += [P("M-66 -296 C-108 -262 -118 -130 -96 -70 C-80 -26 80 -26 96 -70 C118 -130 108 -262 66 -296 C40 -310 -40 -310 -66 -296Z", PELO, 3),
          P("M-50 -250 C-64 -200 -62 -110 -44 -64 C-20 -44 20 -44 44 -64 C62 -110 64 -200 50 -250 C30 -262 -30 -262 -50 -250Z", PELO2, None, vol=False)]
    for x, y in [(-84, -210), (-90, -160), (-82, -110), (84, -210), (90, -160), (82, -110), (-30, -120), (26, -96), (0, -150)]:
        f.append(T(f"M{x} {y} q{4 if x < 0 else -4} 10 {2 if x < 0 else -2} 20", "#7a6650", 2.2, .8))
    # braço esquerdo (da pessoa que olha): segura o celular
    f += [P("M-72 -284 C-120 -262 -130 -192 -112 -160 C-98 -136 -62 -146 -30 -186 L-42 -214 C-62 -196 -84 -184 -90 -196 C-96 -214 -84 -250 -60 -266Z", "#a39077", 2.8)]
    if pose == "feliz":
        # braço direito levantado, acenando com as três garras abertas
        f += [P("M72 -284 C108 -300 128 -340 134 -392 C136 -408 116 -414 110 -398 C104 -356 92 -322 60 -300Z", "#a39077", 2.8),
              garra(120, -404, -70, 30, 5), garra(126, -400, -48, 32, 5), garra(130, -394, -26, 30, 5)]
    else:
        f += [P("M72 -284 C120 -262 130 -192 112 -160 C98 -136 62 -146 30 -186 L42 -214 C62 -196 84 -184 90 -196 C96 -214 84 -250 60 -266Z", "#a39077", 2.8)]
    # celular verde
    f += [P("M-26 -236 C-26 -244 -20 -248 -14 -248 H14 C20 -248 26 -244 26 -236 V-160 C26 -154 20 -150 14 -150 H-14 C-20 -150 -26 -154 -26 -160Z", "#3f6b4c", 2.8, vol=False),
          P("M-18 -238 H18 V-166 H-18Z", "#d6e4d6", None, vol=False), T("M-10 -220 H10 M-10 -208 H6 M-10 -196 H10", "#3f6b4c", 3)]
    # garras da mão esquerda abraçando o celular
    f += [garra(-34, -204, -12, 30, 4.6), garra(-36, -192, 2, 30, 4.6), garra(-36, -180, 16, 28, 4.6)]
    if pose != "feliz":
        f += [garra(34, -204, 192, 30, 4.6), garra(36, -192, 178, 30, 4.6), garra(36, -180, 164, 28, 4.6)]
    f += _tonho_cabeca(pose == "feliz")
    return f, (-170, -470, 340, 486)


# ------------------------------------------------------------------ Jaci
def jaci(pose="corpo"):
    f = [sombra_chao(0, 230, 12)]
    cauda = [P("M140 -156 C210 -178 292 -170 318 -130 C332 -104 330 -66 318 -36 C314 -20 306 -8 298 -4 C296 -18 290 -24 286 -10 C280 -2 276 -20 270 -26 C266 -12 258 -6 254 -18 C250 -30 244 -28 238 -14 C232 -10 228 -30 224 -38 C220 -26 212 -22 208 -34 C204 -44 196 -50 190 -60 C170 -80 146 -104 140 -124Z", "#5f4b39", 3),
             T("M180 -150 C230 -150 280 -132 300 -96 M200 -120 C240 -114 274 -96 292 -40 M170 -126 C200 -112 230 -90 248 -40 M210 -150 C250 -140 290 -110 310 -60 M190 -100 C212 -84 226 -66 232 -44", "#3f3026", 2.2, .8)]
    if pose == "feliz":
        cauda = G(cauda, "rotate(-14 150 -130)")
    f += cauda
    # pernas do outro lado (mais escuras)
    f += [P("M96 -84 C100 -56 98 -24 96 -4 C96 2 120 2 120 -4 C122 -30 126 -60 128 -86Z", "#3c2f24"),
          P("M-66 -96 C-70 -60 -70 -24 -68 -6 C-66 2 -44 2 -44 -6 C-44 -30 -42 -64 -40 -96Z", "#cfc4ae")]
    # corpo, pelo grisalho
    f += [P("M-120 -150 C-96 -196 40 -204 140 -172 C192 -152 194 -92 162 -70 C120 -48 -60 -50 -108 -80 C-130 -100 -136 -130 -120 -150Z", "#8d7860", 3)]
    for x, y in [(-40, -160), (0, -172), (40, -176), (80, -168), (120, -154), (20, -120), (70, -110), (120, -100), (-20, -96), (150, -120)]:
        f.append(T(f"M{x} {y} q10 4 18 2", "#6b5845", 2.2, .8))
    # perna de trás deste lado, escura
    f += [P("M118 -110 C132 -76 130 -34 126 -14 C124 -4 128 2 140 2 C156 2 160 -6 154 -12 C152 -40 160 -80 160 -112Z", "#4a3a2c")]
    # faixa preta com borda clara: do peito sobe na diagonal pelo ombro até o meio das costas
    f += [P("M-128 -120 C-104 -122 -84 -136 -60 -156 C-30 -180 14 -190 80 -184 L64 -182 C8 -184 -34 -170 -62 -146 C-84 -126 -104 -112 -126 -112Z", "#ece4d2", None, vol=False),
          P("M-126 -112 C-104 -112 -84 -126 -62 -146 C-34 -170 8 -184 64 -182 C20 -168 -14 -150 -42 -124 C-64 -104 -88 -90 -112 -88 C-124 -92 -130 -102 -126 -112Z", "#221813", None, vol=False)]
    # pata da frente deste lado: clara, pulseira preta, anda sobre os nós com a garra dobrada
    f += [P("M-96 -104 C-102 -64 -100 -24 -96 -8 C-92 2 -64 2 -64 -8 C-66 -30 -62 -70 -58 -104Z", "#e9e0cc"),
          P("M-100 -40 C-86 -36 -74 -36 -62 -40 L-63 -24 C-74 -20 -88 -20 -99 -24Z", "#221813", None, vol=False),
          P("M-98 -10 C-104 -14 -108 -8 -104 -2 C-100 2 -94 0 -94 -4Z", "#2e2119", 1.8, vol=False)]
    # cabeça e focinho tubular comprido
    f += [P("M-104 -168 C-138 -184 -172 -174 -204 -160 C-244 -144 -292 -130 -314 -124 C-322 -121 -322 -111 -314 -109 C-282 -106 -232 -110 -192 -116 C-158 -120 -128 -114 -106 -106 C-96 -124 -94 -150 -104 -168Z", "#a5937a", 3),
          E(-314, -116, 4, 4.5, "#2a1c14"),
          T("M-300 -112 C-260 -113 -220 -116 -190 -120", "#7a6650", 2, .6),
          P("M-124 -172 C-134 -186 -118 -194 -110 -180Z", "#8d7860", 2.2, vol=False)]
    if pose == "feliz":
        f += [T("M-166 -150 C-162 -156 -154 -156 -150 -150", "#140d09", 3)]
    else:
        f += [E(-158, -149, 4.2, 4.6, "#140d09"), E(-159, -151, 1.4, 1.4, "#fff")]
    # óculos de bibliotecária, pousados no focinho, com a correntinha
    f += [{"svg": '<circle cx="-160" cy="-148" r="11" fill="#ffffff" fill-opacity=".14" stroke="#5a3a26" stroke-width="2.6"/>', "volume": False},
          T("M-149 -150 L-118 -160 M-171 -146 C-176 -144 -180 -140 -182 -136", K, 2.2)]
    return f, (-340, -230, 690, 248)


# ------------------------------------------------------------------ retrato redondo
def retrato_de(quem):
    """Recorte do rosto para o retrato redondo (viewbox em unidades do bicho)."""
    return {"capybara": (-240, -270, 200, 200), "tonho": (-110, -470, 220, 220), "jaci": (-250, -222, 175, 175)}[quem]
