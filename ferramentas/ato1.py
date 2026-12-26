"""Ato 1 · Descobrir: mundos 1 (Start), 2 (Files) e 3 (Web)."""
from conteudo import *

M = []

# pastas de um computador de telecentro, reaproveitadas nos laboratórios do mundo 1
def pc_biblioteca():
    return {"pastas": [
        {"id": "doc", "nome": L("Documentos", "Documents"), "filhos": [
            {"id": "carta", "nome": "carta-para-a-neta.docx", "tam": 24000}]},
        {"id": "fotos", "nome": L("Fotos", "Photos"), "filhos": [
            {"id": "festa", "nome": "festa-junina.jpg", "tam": 2400000, "mostra": L("Uma foto da quadrilha na praça de Igará.", "A photo of the square dance in Igará square.")},
            {"id": "rio", "nome": "rio-cheio.jpg", "tam": 3100000}]},
        {"id": "down", "nome": "Downloads", "filhos": []}]}

# ======================= Mundo 1 · Start =======================
M.append(missao("m01a", 1, L("O computador da biblioteca", "The library computer"), "capybara",
  L("O Seu Tonho chegou ao telecentro de Igará com um pen drive na mão e uma dúvida: “é para apertar uma vez ou duas?”. A Jaci deixou o computador da biblioteca ligado para ele. Hoje ninguém tem pressa: vamos conhecer a máquina, a área de trabalho e o que o mouse faz em cada clique.",
    "Seu Tonho arrived at the Igará telecentre with a pen drive in his hand and a question: “do I press once or twice?”. Jaci left the library computer on for him. Nobody's in a hurry today: let's get to know the machine, the desktop and what the mouse does with each click."),
  L("Todo aparelho tem um jeito de **entrar** (teclado, mouse, tela de toque, microfone), um jeito de **mostrar** (tela, alto-falante) e um lugar onde as coisas ficam **guardadas** (o armazenamento). Quando o computador liga, aparece a **área de trabalho**: o fundo com **ícones**, que são desenhinhos de pastas, arquivos e programas.\n"
    "- **Um clique** com o botão esquerdo **escolhe** (seleciona) um ícone: ele fica destacado, e nada abre.\n"
    "- **Dois cliques rápidos** (duplo clique) **abrem**. No teclado, é o mesmo que escolher e apertar **Enter**.\n"
    "- O **botão direito** abre um **menu** com o que dá para fazer com aquele item: abrir, renomear, apagar. No teclado, é a tecla de menu ou **Shift + F10**.\n"
    "O que abre aparece numa **janela**, com o nome em cima e o botão de fechar no canto.",
    "Every device has a way **in** (keyboard, mouse, touch screen, microphone), a way to **show** (screen, speaker) and a place where things are **kept** (storage). When the computer starts, the **desktop** appears: the background with **icons**, little drawings of folders, files and programs.\n"
    "- **One click** with the left button **chooses** (selects) an icon: it gets highlighted, and nothing opens.\n"
    "- **Two quick clicks** (double-click) **open**. On the keyboard, it's the same as choosing and pressing **Enter**.\n"
    "- The **right button** opens a **menu** with what you can do with that item: open, rename, delete. On the keyboard, it's the menu key or **Shift + F10**.\n"
    "What opens appears in a **window**, with its name on top and the close button in the corner."),
  [termo(L("Ícone", "Icon"), L("Desenho pequeno que representa uma pasta, um arquivo ou um programa.", "A small drawing that stands for a folder, a file or a program.")),
   termo(L("Duplo clique", "Double-click"), L("Dois cliques rápidos com o botão esquerdo: abre o item.", "Two quick clicks with the left button: opens the item.")),
   termo(L("Menu de contexto", "Context menu"), L("A lista que aparece com o botão direito, com o que dá para fazer com aquele item.", "The list that appears with the right button, with what you can do with that item."))],
  [classificar(L("O Seu Tonho apontou para cada parte. Para que serve cada uma?", "Seu Tonho pointed at each part. What is each one for?"),
     [("entra", L("Entrada (a gente manda)", "Input (we send)")), ("mostra", L("Saída (o aparelho mostra)", "Output (the device shows)")), ("guarda", L("Guarda as coisas", "Keeps things"))],
     [(L("Teclado", "Keyboard"), "entra"), (L("Mouse", "Mouse"), "entra"), (L("Tela do monitor", "Monitor screen"), "mostra"),
      (L("Caixinha de som", "Speaker"), "mostra"), (L("Pen drive", "Pen drive"), "guarda"), (L("Microfone do fone de ouvido", "Headset microphone"), "entra")],
     L("Teclado, mouse e microfone **mandam** informação para o aparelho. Tela e som **mostram** o resultado. Pen drive, cartão de memória e o disco de dentro do computador **guardam** arquivos. A tela do celular é as duas coisas ao mesmo tempo: mostra e recebe o toque.",
       "Keyboard, mouse and microphone **send** information to the device. Screen and sound **show** the result. Pen drive, memory card and the disk inside the computer **keep** files. A phone screen is both at once: it shows and receives touch."),
     [L("Pergunte: com isso eu falo com o computador, ou o computador fala comigo?", "Ask: with this do I talk to the computer, or does the computer talk to me?"), L("O pen drive não manda nem mostra nada sozinho: ele guarda.", "The pen drive doesn't send or show anything by itself: it keeps.")]),
   lab(L("Abra a pasta de fotos, veja o menu de um arquivo e abra a foto da festa", "Open the photos folder, see a file's menu and open the party photo"),
     "arquivos", pc_biblioteca(),
     [meta(L("Abrir uma pasta com **duplo clique** (ou escolher e apertar Enter)", "Open a folder with a **double-click** (or choose it and press Enter)"), ["usou", "abrir", ["duploClique", "enter"]]),
      meta(L("Abrir o **menu do botão direito** de um arquivo (ou Shift + F10)", "Open a file's **right-click menu** (or Shift + F10)"), ["usou", "menu", ["botaoDireito", "teclado"]]),
      meta(L("Abrir a foto **festa-junina**", "Open the **festa-junina** photo"), ["abriu", "festa"])],
     [{"a": "abrir", "id": "fotos", "via": "duploClique"}, {"a": "menu", "id": "rio", "via": "botaoDireito"}, {"a": "abrir", "id": "festa", "via": "menu"}],
     L("Duplo clique (ou Enter) abre a pasta **Fotos**. O botão direito em cima de um arquivo mostra o menu dele, com Abrir, Renomear e Mover para a lixeira. Escolher **Abrir** no menu é outro caminho para abrir: o computador quase sempre oferece mais de um jeito de fazer a mesma coisa.",
       "A double-click (or Enter) opens the **Photos** folder. Right-clicking a file shows its menu, with Open, Rename and Move to bin. Choosing **Open** in the menu is another way to open: computers nearly always offer more than one way to do the same thing."),
     [L("Clique duas vezes, rápido, em cima da pasta Fotos. Se preferir o teclado: Tab até ela e Enter.", "Click twice, quickly, on the Photos folder. If you prefer the keyboard: Tab to it and Enter."), L("Dentro da pasta, clique com o botão direito numa foto. No menu, escolha Abrir na festa-junina.", "Inside the folder, right-click a photo. In the menu, choose Open on festa-junina.")],
     permite=["renomear", "apagar", "lixeira"])],
  escolha(L("Na casa da filha, o Seu Tonho dá um clique só num ícone e nada abre. O que aconteceu?", "At his daughter's, Seu Tonho clicks an icon once and nothing opens. What happened?"),
     [(L("O ícone ficou escolhido (selecionado); para abrir, são dois cliques rápidos ou Enter", "The icon got chosen (selected); to open, it takes two quick clicks or Enter"), True, L("Isso: um clique escolhe, dois abrem.", "Right: one click chooses, two open.")),
      (L("O computador travou e precisa ser desligado no botão da tomada agora mesmo", "The computer froze and must be switched off at the plug right now"), False, L("Nada travou: o ícone só foi escolhido. Desligar na tomada pode estragar arquivos abertos.", "Nothing froze: the icon was only chosen. Pulling the plug can damage open files.")),
      (L("O programa não existe nesse computador e precisa ser comprado na loja", "The program doesn't exist on that computer and has to be bought in a shop"), False, L("O ícone está ali: ele só ainda não foi aberto.", "The icon is right there: it just hasn't been opened yet."))],
     L("Um clique **seleciona**; dois cliques rápidos ou Enter **abrem**. No celular é diferente: um toque já abre, e o “toque longo” faz o papel do botão direito.",
       "One click **selects**; two quick clicks or Enter **open**. On a phone it's different: one tap opens, and a “long press” does the right button's job."),
     [L("O que um clique só faz no computador?", "What does a single click do on a computer?"), L("Escolher não é abrir.", "Choosing isn't opening.")]),
  L("Um clique **escolhe**, dois cliques (ou Enter) **abrem**, o botão direito (ou Shift + F10) mostra **o que dá para fazer** com aquilo.", "One click **chooses**, two clicks (or Enter) **open**, the right button (or Shift + F10) shows **what you can do** with it."),
  [escolha(L("Você quer apagar um arquivo, mas não acha o botão. Onde costuma estar essa opção?", "You want to delete a file but can't find the button. Where is that option usually?"),
     [(L("No menu do botão direito, em cima do próprio arquivo", "In the right-click menu, on the file itself"), True, L("Isso: o menu de contexto lista o que dá para fazer com o item.", "Right: the context menu lists what you can do with the item.")),
      (L("Desligando e ligando o computador de novo, para ele perguntar", "By switching the computer off and on again, so it asks"), False, L("Reiniciar não apaga nem pergunta nada.", "Restarting neither deletes nor asks anything.")),
      (L("No botão de volume do teclado, segurando por cinco segundos", "In the keyboard's volume key, held for five seconds"), False, L("Volume só mexe no som.", "Volume only changes the sound."))],
     L("O botão direito mostra o menu de contexto: abrir, renomear, apagar, copiar.", "The right button shows the context menu: open, rename, delete, copy."),
     [L("Qual botão mostra “o que dá para fazer com isso”?", "Which button shows “what you can do with this”?"), L("É o botão direito.", "It's the right button.")])],
  resumo=L("Primeiro dia do Seu Tonho no computador da biblioteca: um clique ou dois?", "Seu Tonho's first day at the library computer: one click or two?")))
