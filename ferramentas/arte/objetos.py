"""Objetos da estante da tela inicial (rodada 2 do crítico): cada atalho vira uma coisa pintada no mesmo guache,
em vez de cartões coloridos. viewbox (-100, -100, 200, 200), base dos objetos em y = 86 (pousam na prateleira)."""
from bichos import P, T, E, K
from cena import R

CR = "#f6efdc"; TE = "#c8664a"; TE2 = "#a6492a"; SA = "#8fb79a"; SA2 = "#3f6b4c"; OC = "#e9b06a"; MA = "#a8774f"; MA2 = "#7a5236"
VB = (-100, -100, 200, 200)

def relogio():  # Revisão: relógio de parede com o pêndulo de madeira
    f = [R(-30, 10, 60, 76, MA, 2.8, rx=8), R(-18, 22, 36, 52, "#8f6644", 2.2, rx=4, vol=False),
         T("M0 22 V58", K, 2.4), E(0, 62, 9, 9, OC, K, 2.2, vol=True),
         E(0, -24, 62, 62, MA2, K, 3, vol=True), E(0, -24, 50, 50, CR, K, 2.6, vol=True)]
    for k in range(12):
        import math
        a = math.radians(k * 30); r1 = 42 if k % 3 else 37
        f.append(T(f"M{math.sin(a)*r1:.1f} {-24-math.cos(a)*r1:.1f} L{math.sin(a)*46:.1f} {-24-math.cos(a)*46:.1f}", K, 3 if k % 3 == 0 else 2))
    f += [T("M0 -24 L0 -58", K, 4), T("M0 -24 L24 -12", TE2, 4), E(0, -24, 5, 5, TE, K, 1.8)]
    return f

def caderno():  # Caderno de dicas: capa sálvia, elástico e a fita marcadora
    return [P("M-58 -70 H50 C58 -70 62 -66 62 -58 V80 C62 84 58 86 50 86 H-58Z", SA, 3),
            R(-58, -70, 18, 156, SA2, 2.4, rx=2, vol=False),
            T("M-50 -56 v6 M-50 -26 v6 M-50 4 v6 M-50 34 v6 M-50 64 v6", CR, 2.6),
            R(-26, -40, 72, 40, CR, 2.4, rx=3, vol=False), T("M-16 -26 h52 M-16 -14 h36", "#8a6a50", 2.6),
            P("M30 -70 V-10 L38 -20 L46 -10 V-70Z", TE, 2.2, vol=False),
            T("M48 -70 V86", MA2, 4)]

def selos():  # Selos: envelope pardo com três selos de borda picotada
    f = [P("M-80 -30 H80 V80 H-80Z", "#e3c998", 3), T("M-80 -30 L0 30 L80 -30", K, 2.4), T("M-80 80 L-20 26 M80 80 L20 26", MA2, 2, .6)]
    for x, y, c, r in ((-48, -64, TE, -8), (4, -70, SA, 5), (50, -58, OC, -3)):
        f.append({"svg": f'<g transform="translate({x} {y}) rotate({r})"><rect x="-22" y="-26" width="44" height="52" fill="{CR}" stroke="#5a3a26" stroke-width="2.2" stroke-dasharray="5 3"/><rect x="-15" y="-19" width="30" height="38" fill="{c}" stroke="#5a3a26" stroke-width="1.8"/><circle cx="0" cy="-2" r="8" fill="{CR}" stroke="#5a3a26" stroke-width="1.6"/></g>', "volume": False})
    return f

def lousa():  # Já sei um pouco: lousinha de giz com moldura e um visto
    return [R(-72, -66, 144, 120, MA, 3, rx=6), R(-60, -54, 120, 96, "#3f5a4a", 2.4, rx=3, vol=False),
            T("M-36 -8 L-12 18 L36 -32", "#f3efe4", 7), T("M-46 -38 h22 M-46 30 h40", "#cfd8cc", 3, .7),
            T("M-30 54 L-44 86 M30 54 L44 86", MA2, 6), R(-20, 54, 40, 8, "#f3efe4", 2, rx=2, vol=False)]

def diploma():  # Certificado: diploma enrolado com fita terracota
    return [P("M-80 10 C-80 -6 -66 -14 -50 -12 L70 -26 C86 -28 92 -14 92 0 C92 14 84 24 70 24 L-50 38 C-66 40 -80 28 -80 10Z", CR, 3),
            E(-56, 13, 12, 25, "#e8dcc0", K, 2.4, vol=True), E(-56, 13, 5, 11, "#d8c7a4", K, 1.8),
            T("M-30 -2 L60 -12 M-30 14 L50 4", "#8a6a50", 2.4, .7),
            P("M8 -18 L26 -20 L30 32 L12 34Z", TE, 2.2, vol=False),
            P("M12 34 L4 70 L16 60 L24 74 L30 32Z", TE2, 2.2, vol=False),
            E(20, 8, 14, 14, OC, K, 2.4, vol=True)]

def prateleira():
    """Tábua de madeira pintada com dois suportes (viewbox 0..1600 x 0..90)."""
    return [R(8, 10, 1584, 34, MA, 3, rx=6), T("M30 22 H1570 M60 32 H900 M1000 30 H1540", MA2, 2, .5),
            P("M120 44 L160 44 L140 84Z", MA2, 2.6), P("M1440 44 L1480 44 L1460 84Z", MA2, 2.6)]

OBJETOS = {"revisao": relogio, "caderno": caderno, "selos": selos, "teste": lousa, "certificado": diploma}


# ------------------------------------------------------------------ caderneta do placar e selinho do dia
def caderneta():
    """Caderneta de capa sálvia aberta (viewbox 0..560 x 0..360): duas páginas creme pautadas, sem nada escrito
    (o CSS escreve XP, nível e dias por cima), espiral no meio, uma fita terracota."""
    f = [P("M20 40 C20 28 28 22 40 22 H520 C532 22 540 28 540 40 V320 C540 332 532 338 520 338 H40 C28 338 20 332 20 320Z", SA, 3.4),
         P("M40 44 C120 34 220 36 276 48 V318 C220 308 120 306 40 316Z", "#fbf6e8", 2.6),
         P("M520 44 C440 34 340 36 284 48 V318 C340 308 440 306 520 316Z", "#fbf6e8", 2.6)]
    for k in range(9):
        y = 90 + k * 25
        f.append(T(f"M60 {y} C130 {y-5} 210 {y-4} 262 {y+1} M298 {y+1} C350 {y-4} 430 {y-5} 500 {y}", "#cfd8e0", 1.8, .9))
    f.append(T("M86 52 V312", "#e8a59a", 1.8, .8))
    for k in range(11):
        y = 56 + k * 24
        f.append(E(280, y, 9, 5.5, "none", "#7d7468", 3))
    f.append(P("M420 22 V96 L432 84 L444 96 V22Z", TE, 2.2, vol=False))
    return f

def selo_dia():
    """Selinho carimbado terracota (viewbox -40..40): borda picotada, uma estrelinha de pegada no meio."""
    return [{"svg": '<rect x="-30" y="-30" width="60" height="60" fill="#f6efdc" stroke="#5a3a26" stroke-width="3" stroke-dasharray="6 4"/>', "volume": False},
            R(-22, -22, 44, 44, TE, 2.4, rx=2),
            E(0, 6, 9, 7, "#f6efdc"), E(-10, -6, 4, 5, "#f6efdc"), E(-3, -12, 4, 5, "#f6efdc"), E(5, -12, 4, 5, "#f6efdc"), E(12, -6, 4, 5, "#f6efdc")]


# ------------------------------------------------------------------ ícones de traço pintados (viewbox -50..50)
def ic_lapis():
    return [P("M-30 30 L-36 40 L-24 36 Z", "#3a2a1c", 2.4, vol=False),
            P("M-30 30 L22 -22 L34 -10 L-18 42 L-36 40 Z", OC, 4.4),
            P("M22 -22 L30 -30 C34 -34 40 -34 42 -30 L46 -26 C48 -22 46 -18 42 -14 L34 -10 Z", TE, 4.4),
            T("M-24 24 L28 -28", "#c98a3e", 3, .8)]

def ic_lixeira():
    return [R(-34, -30, 68, 10, "#c9c2b0", 4.4, rx=3), R(-12, -40, 24, 10, "#c9c2b0", 4, rx=3),
            P("M-28 -20 H28 L22 40 H-22 Z", "#e3dccb", 4.4), T("M-12 -8 V28 M0 -8 V28 M12 -8 V28", "#5a3a26", 4)]

def ic_pasta():
    return [P("M-40 -26 C-40 -30 -37 -32 -34 -32 H-12 L-4 -24 H34 C38 -24 40 -22 40 -18 V30 C40 34 38 36 34 36 H-34 C-38 36 -40 34 -40 30 Z", "#c98a3e", 4.4),
            P("M-40 -12 H40 V30 C40 34 38 36 34 36 H-34 C-38 36 -40 34 -40 30 Z", OC, 4.4)]

def ic_envelope():
    return [R(-40, -26, 80, 56, CR, 4.4, rx=4), T("M-38 -24 L0 6 L38 -24", "#5a3a26", 4.4), T("M-38 28 L-12 4 M38 28 L12 4", "#5a3a26", 3, .7)]

def ic_cadeado():
    return [T("M-18 -6 V-18 C-18 -42 18 -42 18 -18 V-6", "#5a3a26", 8), T("M-18 -6 V-18 C-18 -42 18 -42 18 -18 V-6", "#c9c2b0", 3.4),
            R(-30, -8, 60, 48, OC, 4.4, rx=6), E(0, 10, 6, 7, "#5a3a26"), P("M-3 14 L-5 28 H5 L3 14Z", "#5a3a26", None, vol=False)]

def ic_cracha():
    return [T("M-10 -44 L0 -30 L10 -44", TE, 5), R(-30, -32, 60, 74, CR, 4.4, rx=6), R(-10, -28, 20, 6, "#5a3a26", None, rx=2, vol=False),
            E(0, -2, 12, 12, SA, "#5a3a26", 3.4), P("M-18 30 C-16 16 16 16 18 30Z", SA, 3.4, vol=False)]

def ic_trilha():
    def pe(x, y, r):
        return {"svg": f'<g transform="translate({x} {y}) rotate({r})"><ellipse cx="0" cy="4" rx="8" ry="10" fill="#a8774f" stroke="#5a3a26" stroke-width="3"/><circle cx="-7" cy="-9" r="3.4" fill="#a8774f" stroke="#5a3a26" stroke-width="2.4"/><circle cx="0" cy="-12" r="3.4" fill="#a8774f" stroke="#5a3a26" stroke-width="2.4"/><circle cx="7" cy="-9" r="3.4" fill="#a8774f" stroke="#5a3a26" stroke-width="2.4"/></g>', "volume": False}
    return [pe(-22, 26, -20), pe(4, 4, 10), pe(-10, -22, -15), pe(22, -34, 20)]

ICONES = {"lapis": ic_lapis, "lixeira": ic_lixeira, "pasta": ic_pasta, "envelope": ic_envelope, "cadeado": ic_cadeado, "cracha": ic_cracha, "trilha": ic_trilha}
