"""Os 12 lugares de Igará por dentro (ou a fachada de perto), para o topo da tela de cada mundo: img/lugar-NN.webp.
1200 x 480, o assunto no terço do meio (o celular recorta o centro), o quarto da direita mais calmo (as personagens
entram por cima pelo CSS). Sem personagens e sem texto legível: os textos são só riscos."""
from bichos import P, T, E, K
from cena import R, mover, parede, janela, vaso, luminaria, quadro, mesa_telecentro
import predios as PR

W, H = 1200, 480
TE, TE2, SA, SA2, OC, OC2, CR, MA, MA2, VI = "#c8664a", "#a6492a", "#8fb79a", "#3f6b4c", "#e9b06a", "#c98a3e", "#f6efdc", "#a8774f", "#7a5236", "#a9cfd3"
TXT = "#8a7a64"


def sala(rodape=300, chao=380):
    return parede(W, H, rodape, chao)

def rua(chao=380, ceu="#dfe9df"):
    f = [R(-10, -10, W + 20, H + 20, ceu, None, rx=0, vol=False)]
    for k in range(5):
        y = 40 + k * 50
        f.append(T(f"M-20 {y} C300 {y-16} 700 {y+14} 1220 {y-8}", "#eef3ee", 22, .5))
    f.append(R(-10, chao, W + 20, H - chao + 10, "#d9c7a4", 2.6, rx=0))
    for k in range(12):
        x = k * 110 + (k % 2) * 30
        f.append(T(f"M{x} {chao + 30 + (k % 3) * 22} h60", "#c2ab84", 3, .7))
    return f

def riscos(x, y, w, n, passo=12, cor=TXT, sw=2.4):
    return [T(" ".join(f"M{x} {y + i * passo} h{w - (i % 3) * w * .18:.0f}" for i in range(n)), cor, sw, .8)]

def balcao(x0, x1, y, alt=90, cor=MA):
    return [R(x0, y, x1 - x0, alt, cor, 2.8, rx=3), R(x0 - 12, y - 14, x1 - x0 + 24, 18, MA2, 2.6, rx=3),
            T(" ".join(f"M{x} {y + 10} V{y + alt - 6}" for x in range(int(x0) + 40, int(x1) - 20, 70)), MA2, 2.2, .6)]

def tela(x, y, w, h, moldura="#3d3a36", fundo="#fbfaf4"):
    return [R(x, y, w, h, moldura, 2.8, rx=12), R(x + 8, y + 8, w - 16, h - 16, fundo, 2, rx=6, vol=False)]


# ------------------------------------------------------------------ os lugares
def l01():  # telecentro por dentro: o computador grande no meio, a janela do rio, a estante
    f = sala()
    f += janela(70, 60, 220, 170)
    f += luminaria(600, -10, 40)
    f += mesa_telecentro(440, 370, .82)
    f += vaso(1080, 380, .8)
    return f

def l02():  # arquivo: três gaveteiros altos, uma gaveta aberta com as pastas coloridas, caixas na prateleira
    f = sala()
    f += [R(60, 70, 260, 14, MA, 2.4, rx=2, vol=False), R(60, 170, 260, 14, MA, 2.4, rx=2, vol=False)]
    for k, c in enumerate((CR, OC, "#e3d8bf", SA)):
        f += [R(76 + k * 60, 22 + (k % 2) * 6, 52, 48 - (k % 2) * 6, c, 2.2, rx=2), R(76 + k * 60, 122, 52, 48, [OC, CR, SA, "#e3d8bf"][k], 2.2, rx=2)]
        f += [R(92 + k * 60, 38 + (k % 2) * 6, 20, 8, CR, 1.6, rx=1, vol=False), R(92 + k * 60, 138, 20, 8, CR, 1.6, rx=1, vol=False)]
    for i, x in enumerate((420, 560, 700)):
        f += [R(x, 140, 124, 240, OC if i != 1 else OC2, 2.8, rx=4)]
        for k in range(4):
            y = 152 + k * 56
            if i == 1 and k == 1:
                continue
            f += [R(x + 10, y, 104, 48, "#f1c27d", 2.2, rx=2, vol=False), R(x + 46, y + 20, 32, 8, MA2, 1.6, rx=3, vol=False)]
    # a gaveta aberta do meio, puxada para a frente, com pastas suspensas
    f += [P("M548 208 L536 262 H696 L684 208Z", "#f6d9a4", 2.6, vol=False), R(536, 262, 160, 30, "#f1c27d", 2.4, rx=2)]
    for k, c in enumerate((SA, TE, CR, SA2, OC, CR)):
        f.append(P(f"M{552 + k * 22} 258 L{556 + k * 22} {196 - (k % 3) * 8} H{572 + k * 22} L{574 + k * 22} 258Z", c, 2, vol=False))
    f += [R(600, 300, 32, 8, MA2, 1.6, rx=3, vol=False)]
    f += vaso(1080, 380, .8)
    return f

def l03():  # casa: o roteador com as antenas e o sinal, o notebook aberto no navegador
    f = sala()
    f += janela(80, 60, 200, 160)
    # mesa com o notebook
    f += [R(420, 300, 360, 24, MA, 2.8, rx=4), R(440, 324, 16, 70, MA2, 2.4, rx=2), R(744, 324, 16, 70, MA2, 2.4, rx=2)]
    f += [P("M480 300 L500 284 H700 L720 300Z", "#d9cdb1", 2.6)]
    f += tela(500, 120, 200, 166, "#4a4540")
    f += [R(508, 128, 184, 22, "#e6ebe6", None, rx=4, vol=False), R(520, 133, 120, 12, "#fbfaf4", 1.6, rx=6, vol=False),
          E(512 + 0, 139, 0, 0, SA)]
    f += riscos(522, 168, 150, 3, 14) + [R(522, 214, 66, 52, SA, 1.8, rx=3, vol=False), R(600, 214, 78, 52, "#f3d9a0", 1.8, rx=3, vol=False)]
    # roteador sobre a mesa, com três antenas e as ondas grandes
    f += [R(340, 262, 80, 30, "#e3d8bf", 2.6, rx=6)] + [E(356 + k * 14, 280, 3, 3, SA2) for k in range(4)]
    f += [T("M352 262 L344 206 M380 262 V200 M408 262 L416 206", K, 3.4)]
    f += [T("M354 186 C362 172 398 172 406 186 M340 174 C352 150 408 150 420 174 M326 162 C342 128 418 128 434 162", TE, 4.4)]
    f += vaso(1080, 380, .8)
    return f

def l04():  # agência dos Correios: escaninhos ao fundo, balcão com cartas, balança e o tablet com o envelope
    f = sala(rodape=290)
    f += [R(70, 40, 300, 230, MA2, 2.8, rx=4)]
    for r in range(4):
        for c in range(5):
            x, y = 82 + c * 57, 52 + r * 54
            f.append(R(x, y, 50, 46, "#8f6644", 2, rx=2, vol=False))
            if (r + c) % 3 != 1:
                f.append(R(x + 6, y + 18 + (c % 2) * 4, 38, 26 - (c % 2) * 4, [CR, "#f3d9a0", "#e3eef0"][(r + c) % 3], 1.6, rx=1, vol=False))
    f += balcao(380, 900, 290)
    # pilha de cartas, uma caixa de papelão e o tablet
    for k in range(5):
        f.append({"svg": f'<g transform="rotate({[-6, 4, -2, 7, -4][k]} 470 {274 - k * 7})"><rect x="430" y="{262 - k * 7}" width="80" height="44" fill="{[CR, "#f3d9a0", CR, "#e3eef0", CR][k]}" stroke="{K}" stroke-width="2"/><path d="M430 {262 - k * 7} L470 {286 - k * 7} L510 {262 - k * 7}" fill="none" stroke="{K}" stroke-width="1.8"/></g>', "volume": False})
    f += [R(550, 200, 120, 78, "#d9b98c", 2.6, rx=2), T("M550 222 H670 M610 200 V222", "#a8774f", 3)]
    f += tela(700, 170, 150, 110, "#4a4540", "#eef3ee") + PR.envelope(775, 250, 74, 48)
    f += vaso(1090, 380, .7)
    return f

def l05():  # gráfica e papelaria: a impressora grande soltando a folha, resmas coloridas, rolos de papel
    f = sala()
    f += [R(70, 60, 280, 14, MA, 2.4, rx=2, vol=False), R(70, 160, 280, 14, MA, 2.4, rx=2, vol=False)]
    for k in range(6):
        f += [R(80 + k * 44, 24, 36, 36, [TE, OC, SA, CR, "#e3eef0", OC][k], 2, rx=2)]
        f += [E(100 + k * 44, 146, 18, 18, [CR, SA, OC, TE, CR, SA][k], K, 2.2, vol=True), E(100 + k * 44, 146, 6, 6, "#d9c7a4", K, 1.6)]
    f += balcao(400, 860, 300)
    # a impressora
    f += [R(470, 190, 260, 110, "#e3d8bf", 2.8, rx=12), R(500, 170, 200, 26, "#d9cdb1", 2.4, rx=4),
          R(490, 236, 220, 12, "#4a4540", None, rx=3, vol=False), E(690, 212, 6, 6, SA, K, 1.6), E(670, 212, 6, 6, OC, K, 1.6)]
    f += [P("M512 242 L500 330 H700 L688 242Z", "#fbfaf4", 2.4, vol=False)] + riscos(530, 270, 140, 4, 13)
    f += [R(530, 136, 140, 40, CR, 2.2, rx=1, vol=False)]
    for k in range(4):
        f += [R(760, 280 - k * 14, 80, 14, [CR, SA, OC, CR][k], 2, rx=1)]
    f += vaso(1080, 380, .8)
    return f

def l06():  # mercadinho: balança grande no balcão, a caderneta aberta, a calculadora, potes e caixotes
    f = sala()
    for r in range(2):
        f += [R(60, 120 + r * 100, 320, 12, MA, 2.4, rx=2, vol=False)]
        for k in range(5):
            x = 76 + k * 62
            f += [R(x, 70 + r * 100, 44, 50, [CR, "#f3d9a0", "#e3eef0", CR, "#f3d9a0"][(k + r) % 5], 2.2, rx=6), R(x - 2, 64 + r * 100, 48, 10, [TE, SA, OC, SA2, TE][k], 2, rx=3, vol=False)]
    f += balcao(400, 880, 300)
    # balança de dois pratos
    f += [T("M520 300 V200 M450 200 H590", K, 4), E(520, 196, 8, 8, OC, K, 2.2),
          P("M420 244 Q450 270 480 244Z", OC, 2.6, vol=False), P("M560 244 Q590 270 620 244Z", OC, 2.6, vol=False),
          T("M450 200 L424 244 M450 200 L476 244 M590 200 L564 244 M590 200 L616 244", K, 2),
          R(490, 294, 60, 10, MA2, 2, rx=2, vol=False)]
    f += [E(440, 236, 12, 10, TE, K, 2), E(456, 238, 10, 9, OC, K, 2), E(590, 238, 14, 8, SA, K, 2)]
    # caderneta aberta e calculadora
    f += [P("M650 296 L660 250 H740 L746 296Z", CR, 2.4, vol=False), P("M746 296 L740 250 H820 L834 296Z", CR, 2.4, vol=False)]
    f += riscos(668, 264, 64, 3, 10, TXT, 2) + riscos(752, 264, 66, 3, 10, TXT, 2)
    f += [R(760, 196, 56, 50, SA2, 2.4, rx=6), R(768, 202, 40, 12, "#cfe2d4", 1.4, rx=2, vol=False)] + [R(768 + (k % 3) * 14, 220 + (k // 3) * 12, 10, 8, CR, 1.2, rx=2, vol=False) for k in range(6)]
    for k in range(2):
        x = 900 + k * 80
        f += [R(x, 330, 70, 50, MA, 2.4, rx=2)] + [E(x + 14 + j * 21, 328, 10, 10, [OC, TE, SA][j], K, 1.6) for j in range(3)]
    return f

def l07():  # a nuvem: uma nuvem grande no céu e as fotos penduradas no varal subindo para ela
    f = rua(chao=400, ceu="#e3eee9")
    f += [P("M480 200 C400 200 396 130 466 118 C462 50 560 26 606 80 C640 40 730 54 726 120 C792 124 796 200 726 200Z", "#f7faf6", 3.4),
          T("M500 120 C510 96 540 86 566 92 M640 80 C660 76 690 86 700 104", "#dfe9df", 6, .9)]
    f += [T("M560 150 V100 M540 120 L560 100 L580 120 M640 100 V150 M620 130 L640 150 L660 130", SA2, 6)]
    # varal com fotos
    f += [T("M200 400 V230 M1000 400 V230", MA2, 7), T("M200 236 C400 300 800 300 1000 236", K, 2.6)]
    for k in range(7):
        x = 270 + k * 100; y = 262 + (abs(3 - k) * -10) + 22
        f.append({"svg": f'<g transform="rotate({[-6, 4, -3, 5, -4, 3, -5][k]} {x} {y})"><rect x="{x - 34}" y="{y}" width="68" height="78" fill="#fbfaf4" stroke="{K}" stroke-width="2.4"/><rect x="{x - 27}" y="{y + 7}" width="54" height="50" fill="{[VI, SA, OC, "#e3eef0", TE, SA, VI][k]}" stroke="{K}" stroke-width="1.6"/><path d="M{x - 27} {y + 50} L{x - 8} {y + 30} L{x + 6} {y + 44} L{x + 14} {y + 36} L{x + 27} {y + 50}" fill="{SA2}" stroke="{K}" stroke-width="1.4"/><circle cx="{x + 14}" cy="{y + 18}" r="5" fill="{OC}"/></g>', "volume": False})
        f.append(R(x - 5, y - 8, 10, 16, MA, 1.6, rx=1, vol=False))
    for k in range(3):
        f.append(T(f"M{470 + k * 130} {250 - k * 4} V{200 - k * 10}", SA2, 3, .7))
    f += [T("M60 400 l-6 -20 M60 400 v-24 M60 400 l8 -18 M1140 400 l-6 -18 M1140 400 v-22", SA2, 3.4)]
    return f

def l08():  # chaveiro: o painel de chaves no meio, o cadeado grande e a máquina de copiar chave
    f = sala()
    f += [R(380, 40, 440, 230, "#d9b98c", 2.8, rx=4)]
    for r in range(4):
        for c in range(9):
            x, y = 410 + c * 47, 66 + r * 52
            f.append(E(x, y, 3, 3, MA2))
            f += PR.chave(x, y + 22, .9, 90 + (c % 3 - 1) * 6)
    f += balcao(360, 860, 300)
    # cadeado grande e a máquina
    f += [T("M470 250 V214 C470 176 540 176 540 214 V250", K, 9), T("M470 250 V214 C470 176 540 176 540 214 V250", "#c9c2b0", 5),
          R(452, 244, 106, 60, OC, 2.8, rx=8), E(505, 266, 7, 9, K), P("M500 270 L496 288 H514 L510 270Z", K, None, vol=False)]
    f += [R(640, 236, 150, 64, SA2, 2.8, rx=6), E(690, 230, 28, 28, "#c9c2b0", K, 2.6), E(690, 230, 8, 8, MA2), R(730, 214, 50, 16, "#c9c2b0", 2, rx=3)]
    f += vaso(1080, 380, .8)
    return f

def l09():  # posto da prefeitura: guichês, a fila com os pedestais e a corda, o totem de senha
    f = sala(rodape=310)
    for k in range(3):
        x = 140 + k * 230
        f += [R(x, 90, 190, 130, CR, 2.6, rx=4), R(x + 14, 104, 162, 90, VI, 2, rx=3, vol=False), E(x + 95, 70, 18, 18, [TE, SA, OC][k], K, 2.4)]
        f += riscos(x + 30, 120, 80, 2, 14)
    f += balcao(120, 860, 220, 160, "#d9c7a4")
    for x in (300, 470, 640):
        f += [T(f"M{x} 380 V300", K, 6), E(x, 296, 8, 8, OC, K, 2), E(x, 382, 18, 5, MA2, None)]
    f += [T("M300 306 C385 336 385 336 470 306 M470 306 C555 336 555 336 640 306", TE, 6)]
    # o totem
    f += [R(760, 170, 90, 210, SA2, 2.8, rx=10), R(772, 184, 66, 56, "#e6ebe6", 2, rx=4, vol=False),
          R(778, 192, 54, 12, SA, None, rx=2, vol=False), R(790, 262, 30, 6, K, None, rx=2, vol=False),
          P("M792 266 H818 L816 304 L805 298 L794 304Z", CR, 2, vol=False), T("M798 278 h14 M798 286 h10", TE2, 2)]
    return f

def l10():  # banca de peixe: o anzol pendurado no toldo, peixe no gelo e o celular com a mensagem suspeita
    f = rua(chao=390)
    f += [R(300, 120, 14, 280, MA2, 2.4, rx=2), R(886, 120, 14, 280, MA2, 2.4, rx=2)]
    f += PR.toldo(280, 920, 92, 40, SA2, CR)
    f += balcao(300, 900, 290, 100)
    f += [R(320, 262, 560, 30, "#e3eef0", 2.4, rx=6)]
    for k in range(7):
        f += PR.peixe(360 + k * 74, 262, 2.1, [SA, VI, SA2, VI, SA, "#7fb0b5", SA][k])
    # o anzol grande pendurado com uma isca
    f += [T("M600 134 V200", K, 2.4)] + PR.anzol(600, 214, 3.2) + [P("M582 228 C578 218 590 212 596 222Z", TE, 2, vol=False)]
    # o celular no balcão com um balão de mensagem e o ponto de alerta
    f += [{"svg": '<g transform="rotate(-8 790 230)"><rect x="752" y="160" width="80" height="140" rx="12" fill="#3d3a36" stroke="#5a3a26" stroke-width="2.6"/><rect x="760" y="172" width="64" height="114" rx="6" fill="#fbfaf4"/><path d="M766 186 h44 a6 6 0 0 1 6 6 v24 a6 6 0 0 1 -6 6 h-30 l-10 8 v-8 h-4 a6 6 0 0 1 -6 -6 v-24 a6 6 0 0 1 6 -6Z" fill="#f3d9a0" stroke="#5a3a26" stroke-width="1.6"/><path d="M772 198 h32 M772 208 h22" stroke="#8a7a64" stroke-width="2.4"/><circle cx="816" cy="186" r="8" fill="#a6492a" stroke="#5a3a26" stroke-width="1.6"/><path d="M816 181 v6 M816 190 v1" stroke="#fff" stroke-width="2"/></g>', "volume": False}]
    return f

def l11():  # banca de jornal: jornais pendurados, revistas e a lupa enorme sobre a notícia
    f = rua(chao=390)
    f += [R(240, 60, 720, 330, SA, 2.8, rx=4), P("M220 60 L260 20 H940 L980 60Z", SA2, 2.8), R(260, 80, 680, 200, "#e9e4cf", 2.4, rx=2, vol=False)]
    f += [T("M270 100 H930", K, 2)]
    for k in range(9):
        x = 290 + k * 72
        f += PR.jornal(x, 172, 56, 66, [CR, "#f3d9a0", CR, "#e3eef0", CR, OC, CR, "#f3d9a0", CR][k], [-3, 2, -2, 3, -1, 2, -3, 1, 2][k])
        f += [R(x - 4, 100, 8, 12, MA, 1.4, rx=1, vol=False)]
    f += balcao(240, 960, 290, 100)
    f += PR.jornal(560, 290, 220, 40, CR, -3)
    f += [T("M650 250 L720 300", MA2, 16), E(600, 220, 52, 52, VI, K, 4.4), E(600, 220, 44, 44, "#dceef0", None, vol=False),
          T("M574 206 h44 M574 222 h52 M574 238 h30", TXT, 3.4), T("M566 196 q10 -16 30 -18", "#fbfaf4", 4)]
    return f

def l12():  # oficina: o robô de lata grande na bancada, a tela ligada e as ferramentas no painel
    f = sala()
    f += [R(60, 50, 280, 200, "#d9b98c", 2.8, rx=4)]
    for k in range(5):
        f += [T(f"M{90 + k * 52} 80 V{150 + (k % 2) * 30}", MA2 if k % 2 else "#8f887a", 8)]
    f += [E(110, 210, 18, 18, "none", K, 4), R(180, 196, 80, 20, OC, 2.2, rx=4)]
    f += [R(380, 300, 520, 26, MA, 2.8, rx=4), R(400, 326, 18, 60, MA2, 2.4, rx=2), R(862, 326, 18, 60, MA2, 2.4, rx=2)]
    f += [T("M560 112 V80", K, 3.4), E(560, 74, 10, 10, TE, K, 2.6),
          R(500, 112, 120, 86, "#c9c2b0", 3, rx=16), R(516, 128, 88, 46, "#e6ebe6", 2.4, rx=8, vol=False),
          E(540, 150, 11, 11, SA2, K, 2), E(580, 150, 11, 11, SA2, K, 2), E(543, 147, 3, 3, "#fff"), E(583, 147, 3, 3, "#fff"),
          T("M546 186 h28", K, 3), R(486, 140, 14, 30, "#b5ad99", 2.4, rx=4), R(620, 140, 14, 30, "#b5ad99", 2.4, rx=4),
          R(490, 204, 140, 96, "#c9c2b0", 3, rx=10), R(526, 222, 68, 42, "#4a4540", 2.4, rx=4, vol=False),
          T("M534 244 L548 232 L560 248 L574 236 L586 244", SA, 3), E(510, 280, 6, 6, OC, K, 1.8), E(610, 280, 6, 6, TE, K, 1.8)]
    f += [T("M490 220 C462 230 452 256 462 280 M630 220 C660 206 670 186 662 164", "#b5ad99", 14), T("M490 220 C462 230 452 256 462 280 M630 220 C660 206 670 186 662 164", K, 2.4, .6)]
    f += tela(700, 150, 170, 140, "#4a4540", "#eef3ee") + riscos(724, 186, 110, 4, 16) + [P("M760 290 L770 300 H800 L810 290Z", "#d9cdb1", 2.2, vol=False)]
    f += vaso(1090, 380, .7)
    return f


LUGARES = {1: l01, 2: l02, 3: l03, 4: l04, 5: l05, 6: l06, 7: l07, 8: l08, 9: l09, 10: l10, 11: l11, 12: l12}
# a pintura é feita em 1200 x 480 e recortada com zoom (o assunto fica maior e o vazio da parede some)
RECORTE = (120, 64, 900, 360)
