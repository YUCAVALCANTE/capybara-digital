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
