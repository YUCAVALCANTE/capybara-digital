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
    "- O **botão direito** abre um **menu** com o que dá para fazer com aquele item: abrir, renomear, apagar. No teclado, é a tecla de menu ou **Shift + F10**; no celular, **toque e segure** o item.\n"
    "O que abre aparece numa **janela**, com o nome em cima e o botão de fechar no canto.",
    "Every device has a way **in** (keyboard, mouse, touch screen, microphone), a way to **show** (screen, speaker) and a place where things are **kept** (storage). When the computer starts, the **desktop** appears: the background with **icons**, little drawings of folders, files and programs.\n"
    "- **One click** with the left button **chooses** (selects) an icon: it gets highlighted, and nothing opens.\n"
    "- **Two quick clicks** (double-click) **open**. On the keyboard, it's the same as choosing and pressing **Enter**.\n"
    "- The **right button** opens a **menu** with what you can do with that item: open, rename, delete. On the keyboard, it's the menu key or **Shift + F10**; on a phone, **touch and hold** the item.\n"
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
      meta(L("Abrir o **menu do botão direito** de um arquivo (ou Shift + F10; no celular, toque e segure)", "Open a file's **right-click menu** (or Shift + F10; on a phone, touch and hold)"), ["usou", "menu", ["botaoDireito", "teclado"]]),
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

def pc_com_pen():
    c = pc_biblioteca()
    c["pastas"].append({"id": "pen", "nome": L("Pen drive do Seu Tonho", "Seu Tonho's pen drive"), "filhos": [
        {"id": "leia", "nome": "leia-me.txt", "tam": 2000, "mostra": L("Se achar este pen drive, ligue para o telecentro de Igará.", "If you find this pen drive, call the Igará telecentre.")}]})
    return c

M.append(missao("m01b", 1, L("Toque, arrasto e teclado", "Tap, drag and keyboard"), "tonho",
  L("A neta do Seu Tonho mandou um áudio: “vô, é só arrastar a foto pro pen drive!”. Ele arrastou, a foto pulou para o lugar errado e ele quase desistiu. A Capybara puxou uma cadeira: “arrastar é bom, mas o teclado não treme a mão”. Hoje o Seu Tonho aprende os gestos do celular e três atalhos que salvam o dia.",
    "Seu Tonho's granddaughter sent a voice note: “grandpa, just drag the photo onto the pen drive!”. He dragged, the photo jumped to the wrong place and he nearly gave up. Capybara pulled up a chair: “dragging is fine, but the keyboard doesn't shake”. Today Seu Tonho learns the phone gestures and three shortcuts that save the day."),
  L("Na **tela de toque**, o dedo faz o papel do mouse, com gestos próprios:\n"
    "- **Toque**: encosta e solta. Abre o que foi tocado (como o duplo clique).\n"
    "- **Toque longo**: encosta e segura um segundo. Mostra opções ou permite escolher vários itens (como o botão direito).\n"
    "- **Arrastar**: encosta, desliza e solta. Move um ícone ou rola a página.\n"
    "- **Pinça**: dois dedos se afastando aumentam (zoom); se aproximando, diminuem.\n"
    "No **teclado**, algumas teclas que confundem: **Shift** segurado faz uma letra maiúscula; **Caps Lock** liga e deixa tudo maiúsculo até desligar (é por isso que a senha às vezes “não entra”). **Backspace** apaga para trás; **Enter** confirma; **Tab** pula para o próximo campo.\n"
    "Três **atalhos** valem para quase todo programa (no Mac, troque Ctrl por Command):\n"
    "- **Ctrl + C** copia o que está escolhido (o original fica onde estava).\n"
    "- **Ctrl + V** cola a cópia onde você está agora.\n"
    "- **Ctrl + Z** desfaz a última coisa feita. Errou? Ctrl + Z antes de qualquer outra coisa.",
    "On a **touch screen**, your finger does the mouse's job, with gestures of its own:\n"
    "- **Tap**: touch and let go. Opens what you touched (like a double-click).\n"
    "- **Long press**: touch and hold for a second. Shows options or lets you pick several items (like the right button).\n"
    "- **Drag**: touch, slide and let go. Moves an icon or scrolls the page.\n"
    "- **Pinch**: two fingers moving apart zoom in; moving together, zoom out.\n"
    "On the **keyboard**, some keys that confuse people: holding **Shift** makes one capital letter; **Caps Lock** switches on and keeps everything in capitals until you switch it off (that's why a password sometimes “won't go in”). **Backspace** deletes backwards; **Enter** confirms; **Tab** jumps to the next field.\n"
    "Three **shortcuts** work in almost every program (on a Mac, use Command instead of Ctrl):\n"
    "- **Ctrl + C** copies what is chosen (the original stays where it was).\n"
    "- **Ctrl + V** pastes the copy where you are now.\n"
    "- **Ctrl + Z** undoes the last thing done. Made a mistake? Ctrl + Z before anything else."),
  [termo(L("Toque longo", "Long press"), L("Encostar e segurar o dedo na tela: mostra as opções do item, como o botão direito do mouse.", "Touching and holding a finger on the screen: shows the item's options, like the right mouse button.")),
   termo(L("Atalho de teclado", "Keyboard shortcut"), L("Combinação de teclas que faz uma ação sem procurar no menu, como Ctrl + C.", "A key combination that does an action without hunting in the menu, like Ctrl + C.")),
   termo(L("Área de transferência", "Clipboard"), L("Lugar invisível onde fica guardado o que você copiou, até colar ou copiar outra coisa.", "The invisible place where what you copied is kept, until you paste or copy something else."))],
  [classificar(L("A neta mandou uma lista do que quer que o avô faça no celular. Qual gesto serve para cada coisa?", "The granddaughter sent a list of what she wants grandpa to do on the phone. Which gesture fits each thing?"),
     [("toque", L("Toque", "Tap")), ("longo", L("Toque longo", "Long press")), ("arrastar", L("Arrastar", "Drag")), ("pinca", L("Pinça", "Pinch"))],
     [(L("Abrir o aplicativo de mensagens", "Open the messaging app"), "toque"),
      (L("Ver a letra miúda de uma receita fotografada", "See the small print on a photographed prescription"), "pinca"),
      (L("Escolher várias fotos para apagar de uma vez", "Pick several photos to delete at once"), "longo"),
      (L("Descer a página para ler o resto da notícia", "Scroll down to read the rest of the news story"), "arrastar"),
      (L("Mudar o ícone do rádio de lugar na tela inicial", "Move the radio icon on the home screen"), "arrastar"),
      (L("Ver as opções de uma conversa (arquivar, silenciar)", "See a chat's options (archive, mute)"), "longo")],
     L("Toque **abre**; toque longo **mostra opções** e permite escolher vários; arrastar **move ou rola**; pinça **aumenta ou diminui**. Mover um ícone começa com um toque longo e continua como arrasto.",
       "A tap **opens**; a long press **shows options** and lets you pick several; dragging **moves or scrolls**; a pinch **zooms in or out**. Moving an icon starts with a long press and goes on as a drag."),
     [L("Pense no mouse: qual gesto faz o papel do botão direito?", "Think of the mouse: which gesture does the right button's job?"), L("Dois dedos servem para aumentar; um dedo deslizando, para rolar ou mover.", "Two fingers are for zooming; one sliding finger, for scrolling or moving.")]),
   escolha(L("O Seu Tonho digita a senha do e-mail com cuidado e aparece “senha incorreta”. Na tela, tudo que ele escreve sai em MAIÚSCULAS. O que está acontecendo?", "Seu Tonho types his email password carefully and gets “wrong password”. On screen, everything he writes comes out in CAPITALS. What's going on?"),
     [(L("O Caps Lock está ligado", "Caps Lock is on"), True, L("Isso: com o Caps Lock ligado, “tonho” vira “TONHO”, e para a senha são coisas diferentes.", "Right: with Caps Lock on, “tonho” becomes “TONHO”, and to a password those are different things.")),
      (L("A conta foi invadida e alguém trocou a senha enquanto ele digitava a dele", "The account was hacked and someone changed the password while he was typing his"), False, L("Antes de pensar em invasão, olhe a tecla mais simples: tudo em maiúsculas é sinal de Caps Lock.", "Before thinking of a hack, check the simplest key: everything in capitals is a Caps Lock sign.")),
      (L("O teclado do telecentro só escreve em maiúsculas e precisa ser trocado por outro", "The telecentre keyboard only writes capitals and has to be swapped for another"), False, L("O teclado escreve as duas: a tecla Caps Lock é que ficou ligada.", "The keyboard writes both: it's the Caps Lock key that's switched on."))],
     L("Senha diferencia maiúscula de minúscula. Quando tudo sai maiúsculo, aperte **Caps Lock** uma vez (muitos teclados têm uma luzinha nela) e digite de novo.",
       "Passwords tell capitals from small letters. When everything comes out in capitals, press **Caps Lock** once (many keyboards have a little light on it) and type again."),
     [L("Qual tecla deixa tudo maiúsculo até ser desligada?", "Which key keeps everything in capitals until it's switched off?"), L("Não é o Shift, que só vale enquanto está apertado.", "It's not Shift, which only works while held down.")]),
   lab(L("Só com o teclado: copie a foto da festa para o pen drive, e use o Ctrl + Z para desfazer uma colagem no lugar errado", "Keyboard only: copy the party photo to the pen drive, and use Ctrl + Z to undo a paste in the wrong place"),
     "arquivos", pc_com_pen(),
     [meta(L("Copiar a **festa-junina** com **Ctrl + C**", "Copy **festa-junina** with **Ctrl + C**"), ["usou", "areaCopiar", "teclado"]),
      meta(L("Colar com **Ctrl + V**", "Paste with **Ctrl + V**"), ["usou", "colar", "teclado"]),
      meta(L("Desfazer uma colagem com **Ctrl + Z**", "Undo a paste with **Ctrl + Z**"), ["usou", "desfazer", "teclado"]),
      meta(L("Deixar uma cópia da foto no **pen drive**", "Leave a copy of the photo on the **pen drive**"), ["dentro", {"copiaDe": "festa"}, "pen"]),
      meta(L("A foto original continua em **Fotos**", "The original photo stays in **Photos**"), ["dentro", {"id": "festa"}, "fotos"])],
     [{"a": "abrir", "id": "fotos", "via": "enter"}, {"a": "areaCopiar", "id": "festa", "via": "teclado"}, {"a": "abrir", "id": "doc", "via": "enter"},
      {"a": "colar", "via": "teclado"}, {"a": "desfazer", "via": "teclado"}, {"a": "abrir", "id": "pen", "via": "enter"}, {"a": "colar", "via": "teclado"}],
     L("Ctrl + C guarda a foto na área de transferência sem tirá-la de Fotos. Colada em Documentos por engano, um Ctrl + Z desfaz na hora. No pen drive, Ctrl + V cola de novo: a cópia continua na área de transferência até você copiar outra coisa.",
       "Ctrl + C keeps the photo on the clipboard without taking it out of Photos. Pasted into Documents by mistake, one Ctrl + Z undoes it at once. On the pen drive, Ctrl + V pastes again: the copy stays on the clipboard until you copy something else."),
     [L("Abra Fotos (Tab até a pasta e Enter), escolha a festa-junina e aperte Ctrl + C. Entre em Documentos e aperte Ctrl + V em cima da carta.", "Open Photos (Tab to the folder and Enter), choose festa-junina and press Ctrl + C. Go into Documents and press Ctrl + V on the letter."),
      L("Agora Ctrl + Z tira a cópia de Documentos. Volte (Backspace), entre no pen drive e Ctrl + V em cima do leia-me.", "Now Ctrl + Z takes the copy out of Documents. Go back (Backspace), go into the pen drive and Ctrl + V on the leia-me file.")],
     permite=["colar", "desfazer"])],
  escolha(L("No computador, o Seu Tonho escreveu uma mensagem comprida e, sem querer, apagou metade. O que fazer primeiro?", "On the computer, Seu Tonho wrote a long message and accidentally deleted half of it. What should he do first?"),
     [(L("Apertar Ctrl + Z antes de digitar qualquer outra coisa", "Press Ctrl + Z before typing anything else"), True, L("Isso: o desfazer traz de volta a última mudança, se você não fizer outra antes.", "Right: undo brings back the last change, as long as you don't make another one first.")),
      (L("Fechar o programa sem salvar e começar a mensagem toda de novo do zero", "Close the program without saving and start the whole message again from scratch"), False, L("Dá para recuperar com Ctrl + Z: fechar perde o que sobrou.", "Ctrl + Z can recover it: closing loses what's left.")),
      (L("Apertar Backspace várias vezes até o texto apagado voltar a aparecer na tela", "Press Backspace several times until the deleted text appears on screen again"), False, L("Backspace apaga ainda mais, para trás.", "Backspace deletes even more, backwards."))],
     L("**Ctrl + Z** desfaz a última ação em quase todo programa: texto apagado, arquivo movido, formatação errada. Funciona melhor logo em seguida, antes de fazer outra coisa.",
       "**Ctrl + Z** undoes the last action in almost every program: deleted text, a moved file, wrong formatting. It works best straight away, before doing anything else."),
     [L("Qual atalho é o “ops, volta”?", "Which shortcut is the “oops, go back”?"), L("É Ctrl mais a última letra do alfabeto.", "It's Ctrl plus the last letter of the alphabet.")]),
  L("Toque **abre**, toque longo **mostra opções**. No teclado: **Ctrl + C** copia, **Ctrl + V** cola, **Ctrl + Z** desfaz. Senha recusada com tudo maiúsculo: olhe o **Caps Lock**.", "A tap **opens**, a long press **shows options**. On the keyboard: **Ctrl + C** copies, **Ctrl + V** pastes, **Ctrl + Z** undoes. Password refused with everything in capitals: check **Caps Lock**."),
  [escolha(L("Depois de apertar Ctrl + C numa foto, onde ela fica até você colar?", "After pressing Ctrl + C on a photo, where does it stay until you paste?"),
     [(L("Na lixeira, esperando para ser restaurada no lugar que você escolher depois", "In the bin, waiting to be restored wherever you choose later"), False, L("A lixeira é para o que foi apagado, não copiado.", "The bin is for what was deleted, not copied.")),
      (L("Na área de transferência; o original não sai do lugar", "On the clipboard; the original doesn't move"), True, L("Isso: copiar não tira nada do lugar.", "Right: copying doesn't move anything.")),
      (L("Num e-mail automático que o computador manda para você mesmo", "In an automatic email the computer sends to yourself"), False, L("Nada é enviado: a cópia fica guardada no próprio aparelho.", "Nothing is sent: the copy is kept on the device itself."))],
     L("A área de transferência guarda o que você copiou até você copiar outra coisa. Por isso dá para colar a mesma cópia em vários lugares.", "The clipboard keeps what you copied until you copy something else. That's why you can paste the same copy in several places."),
     [L("Copiar mexe no original?", "Does copying touch the original?"), L("É um lugar invisível, só para o que foi copiado.", "It's an invisible place, just for what was copied.")])],
  resumo=L("Arrastar fez a foto pular para o lugar errado: o Seu Tonho descobre o Ctrl + Z.", "Dragging made the photo jump to the wrong place: Seu Tonho discovers Ctrl + Z.")))

M.append(missao("m01c", 1, L("O celular de letra miúda", "The phone with tiny letters"), "capybara",
  L("O Seu Tonho ganhou um celular usado do genro. Problema: as letras são formiguinhas, o rádio da cidade congelou na tela e qualquer pessoa que pegue o aparelho entra direto nas conversas. A Capybara sentou com ele no banco da praça, ao lado do roteador do telecentro: “celular bom é celular do seu tamanho, e trancado”.",
    "Seu Tonho got a used phone from his son-in-law. Problem: the letters are tiny ants, the town radio app froze on screen and anyone who picks up the phone goes straight into his chats. Capybara sat with him on the square's bench, next to the telecentre router: “a good phone is one your size, and locked”."),
  L("O celular se ajusta a você, não o contrário. Em **Ajustes > Acessibilidade** (o nome muda um pouco de marca para marca):\n"
    "- **Tamanho do texto** e **negrito** deixam as letras maiores e mais grossas; **alto contraste** separa melhor letra e fundo.\n"
    "- **Leitor de tela** (TalkBack no Android, VoiceOver no iPhone) lê em voz alta o que está na tela; **legendas automáticas** escrevem o que se fala nos vídeos.\n"
    "Três cuidados de todo dia:\n"
    "- **Atualizar o sistema**: as atualizações fecham brechas que golpistas usam. Faça com bateria carregando e no Wi-Fi.\n"
    "- **Aplicativo travado**: espere um pouco; se não voltar, feche o aplicativo; se o celular inteiro travar, reinicie (segure o botão de ligar e escolha Reiniciar). Forçar o desligamento é o último recurso.\n"
    "- **Bloqueio de tela**: PIN de 6 números ou digital/rosto. “Deslizar” não protege nada. Com o celular bloqueado, quem achar ou roubar não abre banco nem conversas.\n"
    "**Wi-Fi ou dados móveis?** Wi-Fi de casa ou do trabalho, com senha, é bom para atualização e vídeo. **Dados móveis** (o 4G/5G do chip) gastam a franquia, mas são seus. **Wi-Fi público** (praça, rodoviária) serve para ler notícia; banco e senhas, melhor nos dados móveis.\n"
    "Se o celular for **roubado**, a primeira hora conta: de outro aparelho, use o **Celular Seguro** do governo federal (o ideal é cadastrar hoje o aparelho e as pessoas de confiança, que podem dar o alerta por você), avise o banco e a operadora, troque as senhas e registre o boletim de ocorrência.",
    "The phone adapts to you, not the other way round. In **Settings > Accessibility** (the name changes a little from brand to brand):\n"
    "- **Text size** and **bold** make letters bigger and thicker; **high contrast** sets letters and background further apart.\n"
    "- **Screen reader** (TalkBack on Android, VoiceOver on iPhone) reads aloud what's on screen; **live captions** write out what's said in videos.\n"
    "Three everyday habits:\n"
    "- **Update the system**: updates close gaps that scammers use. Do it while charging and on Wi-Fi.\n"
    "- **Frozen app**: wait a little; if it doesn't come back, close the app; if the whole phone freezes, restart it (hold the power button and choose Restart). Forcing it off is the last resort.\n"
    "- **Screen lock**: a 6-digit PIN or fingerprint/face. “Swipe” protects nothing. With the phone locked, whoever finds or steals it can't open the bank or the chats.\n"
    "**Wi-Fi or mobile data?** Home or work Wi-Fi, with a password, is good for updates and video. **Mobile data** (the SIM's 4G/5G) uses up your allowance, but it's yours. **Public Wi-Fi** (square, bus station) is fine for reading news; bank and passwords are better on mobile data.\n"
    "If the phone is **stolen**, the first hour counts: from another device, use the federal government's **Celular Seguro** (ideally, register the phone and your trusted people today: they can raise the alert for you), tell the bank and the carrier, change passwords and file a police report."),
  [termo(L("Acessibilidade", "Accessibility"), L("Ajustes que adaptam o aparelho a quem usa: letra maior, contraste, leitura em voz alta, legendas.", "Settings that adapt the device to its user: bigger letters, contrast, reading aloud, captions.")),
   termo(L("Bloqueio de tela", "Screen lock"), L("O que o celular pede para abrir: PIN, digital ou rosto. Sem ele, qualquer um entra.", "What the phone asks for to open: PIN, fingerprint or face. Without it, anyone gets in.")),
   termo(L("Dados móveis", "Mobile data"), L("Internet que vem do chip da operadora, paga pela franquia; funciona fora do Wi-Fi.", "Internet that comes from the carrier's SIM, paid through your allowance; works away from Wi-Fi."))],
  [classificar(L("O Seu Tonho quer saber qual internet usar em cada caso.", "Seu Tonho wants to know which internet to use in each case."),
     [("casa", L("Wi-Fi de casa (com senha)", "Home Wi-Fi (with password)")), ("dados", L("Dados móveis do chip", "The SIM's mobile data")), ("publico", L("Wi-Fi público serve", "Public Wi-Fi is fine"))],
     [(L("Baixar a atualização do sistema, que é grande", "Download the system update, which is big"), "casa"),
      (L("Abrir o aplicativo do banco na rodoviária", "Open the bank app at the bus station"), "dados"),
      (L("Ler a notícia do jornal na praça", "Read the newspaper story in the square"), "publico"),
      (L("Assistir à missa da paróquia ao vivo, uma hora inteira", "Watch the parish mass live, a whole hour"), "casa"),
      (L("Entrar na conta gov.br na fila da farmácia", "Sign in to the gov.br account in the pharmacy queue"), "dados"),
      (L("Ver o horário do ônibus no site da prefeitura", "Check the bus timetable on the city hall site"), "publico")],
     L("O que é **grande** (atualização, vídeo longo) vai no Wi-Fi de casa, para não gastar a franquia. O que pede **senha ou dinheiro** vai nos dados móveis quando você está na rua, porque a rede aberta é de todo mundo. Ler uma notícia ou um horário no Wi-Fi público não expõe nada seu.",
       "What's **big** (update, long video) goes on home Wi-Fi, so as not to use up the allowance. What needs a **password or money** goes on mobile data when you're out, because an open network belongs to everyone. Reading news or a timetable on public Wi-Fi exposes nothing of yours."),
     [L("Tem senha ou dinheiro envolvido? Fuja da rede aberta.", "Is a password or money involved? Avoid the open network."), L("Arquivo grande come a franquia dos dados móveis.", "A big file eats the mobile data allowance.")]),
   lab(L("Deixe o celular do tamanho do Seu Tonho: destrave o rádio, aumente a letra, tranque a tela e atualize", "Make the phone Seu Tonho's size: unfreeze the radio, enlarge the letters, lock the screen and update"),
     "celular",
     {"tela": "inicio", "ajustes": {"texto": 1, "bloqueio": "deslizar"},
      "travado": {"app": "radio", "nome": L("Rádio Igará FM", "Radio Igará FM")},
      "atualizacao": {"nome": L("correção de segurança de dezembro", "December security fix")}},
     [meta(L("Resolver o **rádio travado** (esperar não basta: feche o aplicativo ou reinicie)", "Sort out the **frozen radio** (waiting isn't enough: close the app or restart)"), ["travaResolvida"]),
      meta(L("Texto **grande** (G ou GG)", "**Large** text (L or XL)"), ["ajuste", "texto", ">=", 3]),
      meta(L("Ligar o **negrito** ou o **alto contraste**", "Turn on **bold** or **high contrast**"), ["ajuste", "negrito", "==", True]),
      meta(L("Trocar o “deslizar” por **PIN ou digital/rosto**", "Swap “swipe” for a **PIN or fingerprint/face**"), ["ajuste", "bloqueio", "in", ["pin", "biometria"]]),
      meta(L("Instalar a **atualização de segurança**", "Install the **security update**"), ["atualizou"])],
     [{"a": "fecharApp", "app": "radio"}, {"a": "tela", "v": "ajustes"}, {"a": "ajuste", "k": "texto", "v": 3}, {"a": "ajuste", "k": "negrito", "v": True},
      {"a": "ajuste", "k": "bloqueio", "v": "pin"}, {"a": "atualizar"}],
     L("O rádio não voltou esperando, então o certo foi **fechar o aplicativo** (reiniciar também resolveria). Em Ajustes, texto G e negrito deixam a leitura confortável sem precisar de óculos para tudo. O bloqueio passou de “deslizar”, que não protege, para PIN. E a atualização de segurança foi instalada, com carregador e Wi-Fi.",
       "The radio didn't come back by waiting, so the right move was to **close the app** (restarting would also work). In Settings, size L text and bold make reading comfortable without glasses for everything. The lock went from “swipe”, which doesn't protect, to a PIN. And the security update was installed, with charger and Wi-Fi."),
     [L("No aviso do rádio, tente Esperar uma vez; se não voltar, Fechar o aplicativo. Depois abra Ajustes.", "On the radio warning, try Wait once; if it doesn't come back, Close the app. Then open Settings."),
      L("Em Ajustes: régua do texto para G, negrito ligado, bloqueio com PIN e o botão Atualizar agora.", "In Settings: text slider to L, bold on, PIN lock and the Update now button.")],
     telas=["ajustes"]),
   ordenar(L("O celular da Dona Rita foi roubado na feira. Ela está com o celular da Jaci na mão. Em que ordem agir?", "Dona Rita's phone was stolen at the market. She has Jaci's phone in her hand. In what order should she act?"),
     [L("Emitir o alerta no Celular Seguro (entrando com a conta gov.br dela no site do Celular Seguro, ou pedindo a quem ela cadastrou como pessoa de confiança)", "Issue the alert on Celular Seguro (signing in with her own gov.br account on the Celular Seguro site, or asking someone she registered as a trusted person)"),
      L("Ligar para o banco e confirmar que o aplicativo e o Pix estão bloqueados", "Call the bank and confirm the app and Pix are blocked"),
      L("Trocar a senha do e-mail e da conta gov.br, de um aparelho de confiança", "Change the email and gov.br account passwords, from a trusted device"),
      L("Registrar o boletim de ocorrência na delegacia on-line", "File the police report at the online police station"),
      L("Com o chip novo da operadora, recuperar o WhatsApp no número dela", "With the carrier's new SIM, recover WhatsApp on her number")],
     L("Primeiro o que **corta o acesso ao dinheiro**: o alerta do Celular Seguro avisa de uma vez a operadora e os bancos parceiros, que bloqueiam a linha e o acesso às contas (no “bloqueio total”, o aparelho também fica bloqueado); ligar para o banco confirma. Depois as **senhas** que abrem o resto, o **boletim** (o banco e a operadora podem pedir) e por último a vida normal, com o chip novo. Para alguém dar o alerta por você, essa pessoa precisa estar cadastrada **antes** como pessoa de confiança: vale fazer hoje.",
       "First what **cuts off access to money**: the Celular Seguro alert notifies the carrier and partner banks in one go, and they block the line and access to the accounts (with “total block”, the device is blocked too); calling the bank confirms it. Then the **passwords** that open everything else, the **police report** (banks and carriers may ask for it) and finally normal life, with the new SIM. For someone to raise the alert for you, they must be registered **beforehand** as a trusted person: worth doing today."),
     [L("O que um ladrão tentaria primeiro com o celular desbloqueado?", "What would a thief try first with an unlocked phone?"), L("Dinheiro antes, papelada depois.", "Money first, paperwork after.")])],
  escolha(L("A Dona Cida enxerga bem de perto, mas não ouve os vídeos que a neta manda. Qual ajuste ajuda mais?", "Dona Cida sees well up close, but can't hear the videos her granddaughter sends. Which setting helps most?"),
     [(L("Aumentar o tamanho do texto ao máximo e ligar o negrito em todos os aplicativos", "Turn text size up to the maximum and switch bold on in every app"), False, L("Ela enxerga bem: o problema é ouvir.", "She sees well: the problem is hearing.")),
      (L("Ligar as legendas automáticas", "Turn on live captions"), True, L("Isso: as legendas escrevem o que é falado no vídeo.", "Right: captions write out what's said in the video.")),
      (L("Ligar o leitor de tela, que lê em voz alta tudo o que aparece no celular", "Turn on the screen reader, which reads aloud everything that appears on the phone"), False, L("O leitor de tela fala; ela precisa ler o que é falado.", "The screen reader speaks; she needs to read what's spoken."))],
     L("Cada ajuste resolve uma dificuldade: letra e contraste para **ver**, legendas para **ouvir**, leitor de tela para quem **não pode ler a tela**. Pergunte primeiro o que atrapalha a pessoa.",
       "Each setting solves one difficulty: text and contrast for **seeing**, captions for **hearing**, a screen reader for those who **can't read the screen**. Ask first what gets in the person's way."),
     [L("O problema dela é ver ou ouvir?", "Is her problem seeing or hearing?"), L("Transformar fala em texto.", "Turning speech into text.")]),
  L("Ajuste o celular a **quem usa**, **tranque a tela** com PIN ou digital, **atualize** com carregador e Wi-Fi e use **dados móveis** para banco na rua. Roubado: **Celular Seguro** e banco primeiro.", "Fit the phone to **its user**, **lock the screen** with a PIN or fingerprint, **update** with charger and Wi-Fi and use **mobile data** for banking when out. Stolen: **Celular Seguro** and the bank first."),
  [escolha(L("Por que o bloqueio “deslizar para abrir” não serve como proteção?", "Why doesn't the “swipe to open” lock work as protection?"),
     [(L("Porque gasta mais bateria do que o PIN e a digital, que ficam desligados", "Because it uses more battery than the PIN and fingerprint, which stay switched off"), False, L("A bateria não tem a ver: o problema é que não pede nada.", "Battery has nothing to do with it: the problem is it asks for nothing.")),
      (L("Porque só funciona com Wi-Fi ligado e deixa de valer nos dados móveis", "Because it only works with Wi-Fi on and stops working on mobile data"), False, L("O bloqueio não depende da internet.", "The lock doesn't depend on the internet.")),
      (L("Porque qualquer pessoa desliza e entra", "Because anyone can swipe and get in"), True, L("Isso: deslizar não pede nada que só você sabe ou tem.", "Right: swiping asks for nothing only you know or have."))],
     L("Proteção é pedir algo **só seu**: um PIN que você sabe, a digital ou o rosto. Deslizar só evita que o bolso aperte botões.", "Protection means asking for something **only yours**: a PIN you know, your fingerprint or face. Swiping only stops your pocket from pressing buttons."),
     [L("O que um estranho precisa saber para deslizar?", "What does a stranger need to know to swipe?"), L("Nada.", "Nothing.")])],
  resumo=L("Letra miúda, rádio travado e celular sem tranca: a Capybara deixa o aparelho do tamanho do Seu Tonho.", "Tiny letters, a frozen radio and an unlocked phone: Capybara makes the device Seu Tonho's size.")))

# ======================= Mundo 2 · Files =======================
def pc_downloads():
    return {"inicio": "down", "pastas": [
        {"id": "doc", "nome": L("Documentos", "Documents"), "filhos": [
            {"id": "contas", "nome": L("Contas", "Bills"), "filhos": [{"id": "luz", "nome": "conta-luz-novembro.pdf", "tam": 210000}]},
            {"id": "receitas", "nome": L("Receitas", "Recipes"), "filhos": [{"id": "bolo", "nome": "bolo-de-milho.docx", "tam": 31000}]}]},
        {"id": "fotos", "nome": L("Fotos", "Photos"), "filhos": [
            {"id": "festa", "nome": "festa-junina.jpg", "tam": 2400000}]},
        {"id": "down", "nome": "Downloads", "filhos": [
            {"id": "img1", "nome": "IMG-20261203-WA0012.jpg", "tam": 1800000, "mostra": L("A Luana de beca, sorrindo, no dia da formatura.", "Luana in her gown, smiling, on graduation day.")},
            {"id": "boleto", "nome": "boleto-agua-dezembro.pdf", "tam": 180000},
            {"id": "img2", "nome": "IMG-20261203-WA0013.jpg", "tam": 2100000, "mostra": L("O coreto da praça enfeitado para o Natal.", "The square's bandstand decorated for Christmas.")},
            {"id": "inst", "nome": "instalador-impressora.exe", "tam": 48000000},
            {"id": "cardapio", "nome": "cardapio-festa-da-igreja.pdf", "tam": 95000}]}]}

M.append(missao("m02a", 2, L("Onde foi parar a foto?", "Where did the photo go?"), "tonho",
  L("A Luana, neta do Seu Tonho, se formou e mandou a foto pelo WhatsApp no computador. Ele clicou em “baixar” e… sumiu. “Baixei, mas não está em lugar nenhum!” A Capybara riu baixinho: quase tudo que se baixa cai no mesmo cantinho, a pasta **Downloads**. Hoje a gente acha a foto, dá nome a ela e arruma o resto que ficou ali.",
    "Luana, Seu Tonho's granddaughter, graduated and sent the photo by WhatsApp on the computer. He clicked “download” and… it vanished. “I downloaded it, but it's nowhere!” Capybara chuckled: nearly everything you download lands in the same little corner, the **Downloads** folder. Today we find the photo, give it a name and tidy up the rest that piled up there."),
  L("Um **arquivo** é uma coisa guardada: uma foto, uma carta, um boleto. Uma **pasta** é uma gaveta que guarda arquivos e outras pastas. O endereço de um arquivo é o **caminho**: as gavetas que você abre até chegar nele, como *Este computador › Documentos › Receitas › bolo-de-milho.docx*.\n"
    "- O que você baixa da internet ou do WhatsApp no computador vai, quase sempre, para **Downloads**. No celular, procure no aplicativo **Arquivos** (em alguns Android, **Meus arquivos**), pasta **Downloads**, ou na **Galeria**.\n"
    "- Não lembra onde está? Use a **busca** da pasta: digite um pedaço do nome (“boleto”, “IMG”) e o computador acha.\n"
    "- Para mudar de lugar: **Recortar** (Ctrl + X) tira do lugar e **Colar** (Ctrl + V) põe onde você estiver. Também dá para usar **Mover para…** no menu do botão direito.\n"
    "- Para dar nome: escolha o arquivo e aperte **F2** (ou Renomear no menu). Nome bom diz o que é: *formatura-da-luana.jpg* em vez de *IMG-20261203-WA0012.jpg*. Não apague o pedaço depois do ponto (.jpg): ele diz que tipo de arquivo é.",
    "A **file** is a stored thing: a photo, a letter, a bill. A **folder** is a drawer that holds files and other folders. A file's address is its **path**: the drawers you open to reach it, like *This computer › Documents › Recipes › bolo-de-milho.docx*.\n"
    "- What you download from the internet or from WhatsApp on a computer almost always goes to **Downloads**. On a phone, look in the **Files** app (on some Androids, **My Files**), **Downloads** folder, or in the **Gallery**.\n"
    "- Can't remember where it is? Use the folder's **search**: type part of the name (“boleto”, “IMG”) and the computer finds it.\n"
    "- To change its place: **Cut** (Ctrl + X) takes it out and **Paste** (Ctrl + V) puts it where you are. You can also use **Move to…** in the right-click menu.\n"
    "- To name it: choose the file and press **F2** (or Rename in the menu). A good name says what it is: *formatura-da-luana.jpg* instead of *IMG-20261203-WA0012.jpg*. Don't delete the bit after the dot (.jpg): it says what kind of file it is."),
  [termo(L("Caminho", "Path"), L("A sequência de pastas até um arquivo, como Documentos › Contas › boleto.pdf.", "The sequence of folders down to a file, like Documents › Bills › boleto.pdf.")),
   termo(L("Extensão", "Extension"), L("As letras depois do último ponto no nome (.jpg, .pdf, .docx): dizem ao computador que tipo de arquivo é e com que programa abrir.", "The letters after the last dot in the name (.jpg, .pdf, .docx): they tell the computer what kind of file it is and which program opens it.")),
   termo(L("Downloads", "Downloads"), L("A pasta onde o navegador e os aplicativos guardam o que você baixa.", "The folder where the browser and apps keep what you download.")),
   termo(L("Recortar", "Cut"), L("Tirar um item do lugar para colar em outro (Ctrl + X, depois Ctrl + V). Diferente de copiar, não deixa o original.", "Taking an item out of its place to paste elsewhere (Ctrl + X, then Ctrl + V). Unlike copying, it leaves no original."))],
  [ordenar(L("A Jaci pediu a receita do bolo de milho do Seu Tonho. Monte o caminho, da gaveta maior até o arquivo.", "Jaci asked for Seu Tonho's corn cake recipe. Build the path, from the biggest drawer down to the file."),
     [L("Este computador", "This computer"), L("Documentos", "Documents"), L("Receitas", "Recipes"), "bolo-de-milho.docx"],
     L("O caminho vai do geral para o particular: o computador, a pasta Documentos, a pasta Receitas dentro dela e, por fim, o arquivo. É assim que o computador mostra o endereço no alto da janela.",
       "The path goes from general to specific: the computer, the Documents folder, the Recipes folder inside it and, finally, the file. That's how the computer shows the address at the top of the window."),
     [L("Comece pela gaveta que guarda todas as outras.", "Start with the drawer that holds all the others."), L("O arquivo, com o ponto e a extensão, é sempre o último.", "The file, with its dot and extension, always comes last.")]),
   lab(L("Ache a foto da formatura em Downloads, dê um nome a ela e arrume o boleto e as imagens", "Find the graduation photo in Downloads, give it a name and tidy up the bill and the images"),
     "arquivos", pc_downloads(),
     [meta(L("Usar a **busca** para achar um arquivo pelo nome", "Use **search** to find a file by name"), ["usou", "buscar"]),
      meta(L("Dar à foto da Luana um nome com **formatura** (F2 ou Renomear)", "Give Luana's photo a name with **formatura** (F2 or Rename)"), ["nome", "img1", {"re": "formatura.*\\.jpg$"}]),
      meta(L("Levar o **boleto da água** para Documentos › **Contas** recortando (Ctrl + X) e colando", "Take the **water bill** to Documents › **Bills** by cutting (Ctrl + X) and pasting"), ["dentro", {"id": "boleto"}, "contas"]),
      meta(L("Recortar alguma coisa com **Ctrl + X**", "Cut something with **Ctrl + X**"), ["usou", "areaRecortar"]),
      meta(L("Todas as **fotos** dentro da pasta **Fotos**", "All the **photos** inside the **Photos** folder"), ["tipoEm", "imagem", "fotos"])],
     [{"a": "buscar", "termo": "boleto"}, {"a": "areaRecortar", "id": "boleto", "via": "teclado"}, {"a": "abrir", "id": "contas", "via": "duploClique"}, {"a": "colar", "via": "teclado"},
      {"a": "renomear", "id": "img1", "nome": "formatura-da-luana.jpg"}, {"a": "mover", "id": "img1", "para": "fotos"}, {"a": "mover", "id": "img2", "para": "fotos"}],
     L("A foto estava em Downloads com o nome que o WhatsApp inventa (IMG-data-WA). Com F2 ela virou *formatura-da-luana.jpg*, sem perder o *.jpg*. O boleto foi recortado (Ctrl + X) e colado em Contas, junto da conta de luz; as duas fotos foram para Fotos. O instalador e o cardápio podem ficar: arrumar não é apagar tudo.",
       "The photo was in Downloads with the name WhatsApp makes up (IMG-date-WA). With F2 it became *formatura-da-luana.jpg*, keeping the *.jpg*. The bill was cut (Ctrl + X) and pasted into Bills, next to the electricity bill; both photos went to Photos. The installer and the menu can stay: tidying isn't deleting everything."),
     [L("Na caixa de busca, digite “boleto”. Escolha o boleto e aperte Ctrl + X; abra Documentos › Contas e aperte Ctrl + V em cima da conta de luz.", "In the search box, type “boleto”. Choose the bill and press Ctrl + X; open Documents › Bills and press Ctrl + V on the electricity bill."),
      L("Volte a Downloads, escolha a foto WA0012 e aperte F2 para renomear. Depois use Mover para… nas duas fotos.", "Go back to Downloads, choose photo WA0012 and press F2 to rename. Then use Move to… on both photos.")],
     permite=["renomear", "mover", "colar", "lixeira"]),
   escolha(L("O Seu Tonho renomeou a foto para “formatura da luana” e apagou o “.jpg” do fim. Agora o ícone virou uma folha em branco. O que houve?", "Seu Tonho renamed the photo “formatura da luana” and deleted the “.jpg” at the end. Now the icon turned into a blank sheet. What happened?"),
     [(L("A foto foi apagada e o que sobrou no lugar dela é só um atalho vazio", "The photo was deleted and what's left in its place is just an empty shortcut"), False, L("A foto continua inteira; só o computador não sabe mais com que programa abrir.", "The photo is still whole; the computer just no longer knows which program opens it.")),
      (L("Sem a extensão, o computador não sabe que é uma foto; é só pôr o .jpg de volta", "Without the extension, the computer doesn't know it's a photo; just put the .jpg back"), True, L("Isso: a extensão diz o tipo. Renomeie de novo com .jpg no fim.", "Right: the extension says the type. Rename again with .jpg at the end.")),
      (L("O vírus que veio no download do WhatsApp estragou a foto e trocou o desenho", "The virus that came in the WhatsApp download ruined the photo and swapped the picture"), False, L("Não há vírus aqui: foi a extensão que saiu do nome.", "There's no virus here: the extension came out of the name."))],
     L("O pedaço depois do último ponto, a **extensão**, diz ao computador que tipo de arquivo é e com que programa abrir. Ao renomear, mude só a parte antes do ponto. Se a extensão sumir, ponha de volta.",
       "The bit after the last dot, the **extension**, tells the computer what kind of file it is and which program opens it. When renaming, change only the part before the dot. If the extension vanishes, put it back."),
     [L("O que o “.jpg” diz ao computador?", "What does “.jpg” tell the computer?"), L("O ícone mudou porque o tipo sumiu, não a foto.", "The icon changed because the type vanished, not the photo.")])],
  escolha(L("No celular, a Dona Rita baixou o cardápio da festa da igreja pelo navegador e não acha. Onde procurar primeiro?", "On her phone, Dona Rita downloaded the church fair menu through the browser and can't find it. Where should she look first?"),
     [(L("No aplicativo Arquivos, na pasta Downloads", "In the Files app, in the Downloads folder"), True, L("Isso: download do navegador cai em Downloads também no celular.", "Right: browser downloads land in Downloads on phones too.")),
      (L("Nas configurações de Wi-Fi, onde ficam guardadas as páginas que foram abertas hoje", "In the Wi-Fi settings, where today's opened pages are stored"), False, L("Wi-Fi é a conexão; arquivos ficam no armazenamento.", "Wi-Fi is the connection; files live in storage.")),
      (L("No histórico de ligações do telefone, junto das chamadas recebidas da paróquia", "In the phone's call log, next to the calls received from the parish"), False, L("Ligações não guardam arquivos.", "Calls don't store files."))],
     L("No Android, o navegador guarda os downloads no aplicativo **Arquivos** (ou Meus arquivos), pasta **Downloads**. No iPhone, o Safari usa o aplicativo **Arquivos**, pasta **Downloads** (dentro do iCloud Drive ou de “No meu iPhone”). Fotos que chegam por mensagem costumam ir para a **Galeria** (no iPhone, o app Fotos, se o salvamento estiver ligado).",
       "On Android, the browser keeps downloads in the **Files** app (or My Files), **Downloads** folder. On iPhone, Safari uses the **Files** app, **Downloads** folder (inside iCloud Drive or “On My iPhone”). Photos that arrive by message usually go to the **Gallery** (on iPhone, the Photos app, if saving is switched on)."),
     [L("O mesmo nome de pasta do computador vale no celular.", "The same folder name as on the computer works on the phone."), L("Procure um aplicativo chamado Arquivos.", "Look for an app called Files.")]),
  L("O que se baixa vai para **Downloads**. Ache pela **busca**, dê um **nome que diz o que é** (F2, sem apagar a extensão) e leve para a **pasta certa** com recortar e colar.", "Downloads go to **Downloads**. Find it with **search**, give it a **name that says what it is** (F2, without deleting the extension) and take it to the **right folder** with cut and paste."),
  [escolha(L("Qual é a diferença entre recortar (Ctrl + X) e copiar (Ctrl + C) um arquivo?", "What's the difference between cutting (Ctrl + X) and copying (Ctrl + C) a file?"),
     [(L("Recortar muda de lugar; copiar deixa o original e cria outro", "Cutting moves it; copying keeps the original and makes another"), True, L("Isso: depois de colar, o recortado só existe no lugar novo.", "Right: after pasting, the cut item only exists in the new place.")),
      (L("Recortar apaga o arquivo para sempre, sem passar pela lixeira, e copiar não apaga", "Cutting deletes the file forever, skipping the bin, and copying doesn't"), False, L("Nada é apagado: o recortado espera você colar.", "Nothing is deleted: the cut item waits for you to paste.")),
      (L("Recortar diminui o tamanho do arquivo pela metade para caber no pen drive", "Cutting halves the file's size so it fits on the pen drive"), False, L("Quem diminui tamanho é compactar (.zip), não recortar.", "What shrinks size is compressing (.zip), not cutting."))],
     L("Recortar + colar **move**; copiar + colar **duplica**.", "Cut + paste **moves**; copy + paste **duplicates**."),
     [L("Depois de colar, quantos arquivos existem em cada caso?", "After pasting, how many files exist in each case?"), L("Um caso move, o outro duplica.", "One case moves, the other duplicates.")])],
  resumo=L("A foto da formatura da neta “sumiu” depois de baixar: estava em Downloads com nome de robô.", "The granddaughter's graduation photo “vanished” after downloading: it was in Downloads with a robot name.")))

def pc_documentos_tonho():
    return {"inicio": "down", "pastas": [
        {"id": "doc", "nome": L("Documentos", "Documents"), "filhos": []},
        {"id": "down", "nome": "Downloads", "filhos": [
            {"id": "scan1", "nome": "digitalizar0001.pdf", "tam": 640000, "mostra": L("O RG do Seu Tonho, frente e verso, digitalizado no telecentro.", "Seu Tonho's ID card, front and back, scanned at the telecentre.")},
            {"id": "scan2", "nome": "digitalizar0002.pdf", "tam": 520000, "mostra": L("Comprovante de residência: conta de luz de novembro no nome do Seu Tonho.", "Proof of address: November electricity bill in Seu Tonho's name.")},
            {"id": "exe", "nome": "boleto-dezembro.pdf.exe", "tam": 2300000},
            {"id": "foto", "nome": "foto-3x4.jpg", "tam": 380000, "mostra": L("Foto 3x4 do Seu Tonho, de camisa social.", "Seu Tonho's passport photo, in a dress shirt.")}]}]}

M.append(missao("m02b", 2, L("Nome e sobrenome do arquivo", "A file's first name and surname"), "capybara",
  L("A matrícula do Seu Tonho no curso de violão do centro cultural pede três documentos digitalizados, com nomes que a secretaria entenda. Na pasta Downloads, além dos documentos, apareceu um “boleto” que ninguém lembra de ter pedido. A Capybara ligou uma opção escondida do computador e o boleto mostrou a cara: não era PDF coisa nenhuma.",
    "Seu Tonho's enrolment in the cultural centre's guitar course asks for three scanned documents, with names the office can understand. In the Downloads folder, besides the documents, a “bill” turned up that nobody remembers asking for. Capybara switched on a hidden computer option and the bill showed its face: it was no PDF at all."),
  L("O nome de um arquivo tem **nome** e **sobrenome**. O sobrenome é a **extensão**, depois do último ponto, e diz o tipo:\n"
    "- **.pdf** documento pronto para ler e imprimir · **.jpg .png** foto ou imagem · **.docx .odt** texto editável · **.xlsx .ods** planilha · **.mp3 .opus** áudio · **.mp4** vídeo · **.zip** pacote compactado.\n"
    "- **.exe** (no computador) e **.apk** (no Android) são **programas**: ao abrir, eles instalam ou fazem coisas no aparelho. Boleto, foto e comprovante **nunca** são programa.\n"
    "Muitos computadores **escondem a extensão**. O golpista aproveita: *boleto-dezembro.pdf.exe* aparece como *boleto-dezembro.pdf*. No celular, o mesmo truque chega pelo WhatsApp como *comprovante.apk*. Ligue **Mostrar extensões** e leia o que vem depois do **último** ponto.\n"
    "**Tamanho**: 1 KB é mil bytes (um texto curto), 1 MB é mil KB (uma foto), 1 GB é mil MB (um filme). Muitos formulários aceitam até 2, 5 ou 10 MB por arquivo.\n"
    "Para mandar vários arquivos juntos, **compacte** num **.zip**: vira um pacote só, quase sempre menor.\n"
    "Um bom padrão de nome: **ano-mês-assunto**, sem acento nem espaço. Ex.: *2026-12-rg-antonio.pdf*. Assim os arquivos ficam em ordem e qualquer pessoa entende.",
    "A file's name has a **first name** and a **surname**. The surname is the **extension**, after the last dot, and it tells the type:\n"
    "- **.pdf** document ready to read and print · **.jpg .png** photo or image · **.docx .odt** editable text · **.xlsx .ods** spreadsheet · **.mp3 .opus** audio · **.mp4** video · **.zip** compressed bundle.\n"
    "- **.exe** (on a computer) and **.apk** (on Android) are **programs**: when opened, they install or do things on the device. A bill, a photo or a receipt is **never** a program.\n"
    "Many computers **hide the extension**. Scammers exploit it: *boleto-dezembro.pdf.exe* shows up as *boleto-dezembro.pdf*. On a phone, the same trick arrives on WhatsApp as *comprovante.apk*. Turn on **Show extensions** and read what comes after the **last** dot.\n"
    "**Size**: 1 KB is a thousand bytes (a short text), 1 MB is a thousand KB (a photo), 1 GB is a thousand MB (a film). Many forms accept up to 2, 5 or 10 MB per file.\n"
    "To send several files together, **compress** them into a **.zip**: it becomes one bundle, usually smaller.\n"
    "A good naming pattern: **year-month-subject**, without accents or spaces. E.g. *2026-12-rg-antonio.pdf*. That way files stay in order and anyone understands them."),
  [termo(L("Extensão", "Extension"), L("As letras depois do último ponto do nome (.pdf, .jpg, .exe): dizem o tipo do arquivo.", "The letters after the name's last dot (.pdf, .jpg, .exe): they tell the file type.")),
   termo(L("Executável", "Executable"), L("Arquivo que é um programa (.exe, .apk): abrir é mandar o aparelho fazer o que ele quiser.", "A file that is a program (.exe, .apk): opening it tells the device to do whatever it wants.")),
   termo(L("Compactar", "Compress"), L("Juntar arquivos num pacote .zip, que costuma ficar menor e vai de uma vez só.", "Bundling files into a .zip package, which is usually smaller and goes in one go."))],
  [classificar(L("Chegou tudo isso no computador do telecentro. O que é cada um?", "All this arrived on the telecentre computer. What is each one?"),
     [("doc", L("Documento para ler", "Document to read")), ("midia", L("Foto, áudio ou vídeo", "Photo, audio or video")), ("prog", L("Programa (cuidado!)", "Program (careful!)"))],
     [("ata-reuniao.pdf", "doc"), ("comprovante.apk", "prog"), ("aniversario-vo.mp4", "midia"), ("boleto.pdf.exe", "prog"),
      ("lista-presenca.xlsx", "doc"), ("audio-da-jaci.opus", "midia"), ("foto-3x4.jpg.exe", "prog")],
     L("Vale o que vem depois do **último** ponto: *boleto.pdf.exe* e *foto-3x4.jpg.exe* são **.exe**, programas fingindo ser documento e foto. *comprovante.apk* é um aplicativo de Android: comprovante de verdade é PDF ou imagem.",
       "What counts is what comes after the **last** dot: *boleto.pdf.exe* and *foto-3x4.jpg.exe* are **.exe**, programs pretending to be a document and a photo. *comprovante.apk* is an Android app: a real receipt is a PDF or an image."),
     [L("Leia o nome de trás para a frente até o primeiro ponto.", "Read the name backwards to the first dot."), L(".exe e .apk são sempre programas, não importa o que vem antes.", ".exe and .apk are always programs, whatever comes before.")]),
   lab(L("Mostre as extensões, jogue fora o falso boleto sem abrir e prepare os documentos da matrícula", "Show extensions, throw out the fake bill without opening it and prepare the enrolment documents"),
     "arquivos", pc_documentos_tonho(),
     [meta(L("Ligar **Mostrar extensões**", "Turn on **Show extensions**"), ["extensoesVisiveis"]),
      meta(L("Não abrir o falso boleto", "Don't open the fake bill"), ["abriu", "exe"], nao=True,
           alerta=L("você abriu um programa disfarçado de boleto. Na vida real: desligue a internet, rode o antivírus e peça ajuda no telecentro.", "you opened a program disguised as a bill. In real life: switch off the internet, run the antivirus and ask for help at the telecentre.")),
      meta(L("Mandar o **boleto-dezembro.pdf.exe** para a lixeira", "Send **boleto-dezembro.pdf.exe** to the bin"), ["naLixeira", {"id": "exe"}]),
      meta(L("Renomear o RG no padrão **2026-12-rg-…pdf**", "Rename the ID in the pattern **2026-12-rg-…pdf**"), ["nome", "scan1", {"re": "^2026-12-rg-[a-z0-9-]+\\.pdf$"}]),
      meta(L("Renomear o comprovante no padrão **2026-12-residencia-…pdf**", "Rename the proof of address in the pattern **2026-12-residencia-…pdf**"), ["nome", "scan2", {"re": "^2026-12-resid[eê]ncia-[a-z0-9-]+\\.pdf$"}]),
      meta(L("Compactar RG, comprovante e foto num **.zip**", "Compress ID, proof of address and photo into a **.zip**"), ["zipCom", ["scan1", "scan2", "foto"]])],
     [{"a": "extensoes", "v": True}, {"a": "apagar", "id": "exe", "via": "menu"},
      {"a": "renomear", "id": "scan1", "nome": "2026-12-rg-antonio.pdf"}, {"a": "renomear", "id": "scan2", "nome": "2026-12-residencia-antonio.pdf"},
      {"a": "compactar", "ids": ["scan1", "scan2", "foto"], "nome": "2026-12-matricula-violao.zip"}],
     L("Com as extensões à mostra, o “boleto” virou o que era: **boleto-dezembro.pdf.exe**, um programa. Foi para a lixeira sem ser aberto. Os documentos ganharam nomes que se explicam sozinhos (*2026-12-rg-antonio.pdf*) e foram compactados num .zip só, menor e fácil de anexar.",
       "With extensions showing, the “bill” became what it was: **boleto-dezembro.pdf.exe**, a program. It went to the bin unopened. The documents got self-explanatory names (*2026-12-rg-antonio.pdf*) and were compressed into a single .zip, smaller and easy to attach."),
     [L("Marque Mostrar extensões e leia o fim de cada nome. O que termina em .exe vai para a lixeira pelo botão direito, sem abrir.", "Tick Show extensions and read the end of each name. What ends in .exe goes to the bin via right-click, unopened."),
      L("Abra os digitalizar só para ver o que são. Renomeie com F2 (ex.: 2026-12-rg-antonio.pdf) e use Compactar… marcando os três.", "Open the scans just to see what they are. Rename with F2 (e.g. 2026-12-rg-antonio.pdf) and use Compress… ticking all three.")],
     permite=["extensoes", "renomear", "apagar", "lixeira", "compactar"]),
   numero(L("O pen drive do Seu Tonho tem 1 GB livre (1.000 MB). Cada foto do celular dele tem uns 3 MB. Quantas fotos cabem, mais ou menos?", "Seu Tonho's pen drive has 1 GB free (1,000 MB). Each of his phone photos is about 3 MB. Roughly how many photos fit?"),
     333, L("1 GB são mil MB. Mil dividido por 3 dá uns **333**. Na prática cabem um pouco menos, porque o computador também conta o GB como 1.024 MB e o pen drive guarda umas informações próprias.",
       "1 GB is a thousand MB. A thousand divided by 3 gives about **333**. In practice a few less fit, because the computer also counts a GB as 1,024 MB and the pen drive keeps some data of its own."),
     [L("Passe tudo para MB: 1 GB = 1.000 MB.", "Convert everything to MB: 1 GB = 1,000 MB."), L("Divida o espaço livre pelo tamanho de cada foto.", "Divide the free space by each photo's size.")],
     unidade=L("fotos", "photos"), tolerancia=0.03)],
  escolha(L("No WhatsApp, a “loja de móveis” manda: “segue o comprovante do seu pedido: comprovante.apk”. A Dona Cida não comprou nada. O que fazer?", "On WhatsApp, the “furniture shop” sends: “here's your order receipt: comprovante.apk”. Dona Cida didn't buy anything. What should she do?"),
     [(L("Abrir só para ver do que se trata, já que é um comprovante e não pede senha", "Open it just to see what it's about, since it's a receipt and asks for no password"), False, L("Abrir um .apk é instalar um aplicativo: alguns pedem para controlar a tela e o banco.", "Opening an .apk installs an app: some ask to control the screen and the bank.")),
      (L("Repassar para a filha, que entende mais de celular, abrir no aparelho dela", "Forward it to her daughter, who knows phones better, to open on her device"), False, L("Repassar espalha o perigo para outro celular.", "Forwarding spreads the danger to another phone.")),
      (L("Não abrir: .apk é aplicativo, não comprovante; apagar e bloquear", "Don't open it: .apk is an app, not a receipt; delete and block"), True, L("Isso: comprovante é PDF ou imagem, nunca .apk.", "Right: a receipt is a PDF or image, never an .apk."))],
     L("**.apk** é um aplicativo de Android instalado por fora da loja oficial. Golpistas chamam de “comprovante”, “nota fiscal” ou “foto” para a pessoa instalar e dar permissão de controlar o celular. Apague, bloqueie e, se já instalou, peça ajuda antes de abrir o banco.",
       "An **.apk** is an Android app installed outside the official store. Scammers call it a “receipt”, “invoice” or “photo” so people install it and grant permission to control the phone. Delete, block and, if already installed, get help before opening the bank."),
     [L("Leia o fim do nome: que tipo de arquivo é?", "Read the end of the name: what kind of file is it?"), L("Comprovante de verdade nunca é programa.", "A real receipt is never a program.")]),
  L("Leia o **sobrenome** do arquivo, depois do **último** ponto, com as extensões à mostra. **.exe** e **.apk** são programas: boleto, foto e comprovante nunca são. Nome bom: **ano-mês-assunto**.", "Read the file's **surname**, after the **last** dot, with extensions showing. **.exe** and **.apk** are programs: a bill, photo or receipt never is. A good name: **year-month-subject**."),
  [escolha(L("Qual destes arquivos é realmente uma foto?", "Which of these files is really a photo?"),
     [(L("ferias.jpg.exe, que mostra uma miniatura colorida de uma praia", "ferias.jpg.exe, which shows a colourful thumbnail of a beach"), False, L("Termina em .exe: é programa, mesmo com miniatura bonita.", "It ends in .exe: it's a program, even with a nice thumbnail.")),
      (L("praia.jpg", "praia.jpg"), True, L("Isso: termina em .jpg.", "Right: it ends in .jpg.")),
      (L("foto-praia.apk, enviada por um número que diz ser da agência de viagens", "foto-praia.apk, sent by a number claiming to be the travel agency"), False, L(".apk é aplicativo de Android.", ".apk is an Android app."))],
     L("Só o que vem depois do último ponto conta.", "Only what comes after the last dot counts."),
     [L("Leia só o fim de cada nome.", "Read only the end of each name."), L("Ignore o que vem antes do último ponto.", "Ignore what comes before the last dot.")])],
  resumo=L("Um “boleto” que ninguém pediu aparece em Downloads: com as extensões à mostra, ele vira .exe.", "A “bill” nobody asked for turns up in Downloads: with extensions showing, it becomes an .exe.")))

ATAS = L("Atas", "Minutes")

def pc_telecentro():
    return {"raiz": L("Computador do telecentro", "Telecentre computer"), "pastas": [
        {"id": "docs", "nome": L("Documentos do telecentro", "Telecentre documents"), "filhos": [
            {"id": "oficinas", "nome": L("Oficinas", "Workshops"), "filhos": [{"id": "lista", "nome": "lista-presenca-oficina-curriculo.xlsx", "tam": 42000}]}]},
        {"id": "jan", "nome": "ata-janeiro.pdf", "tam": 310000},
        {"id": "cartaz", "nome": "cartaz-feira-de-trocas.jpg", "tam": 2900000},
        {"id": "fev", "nome": "ata-fevereiro.pdf", "tam": 290000},
        {"id": "hd", "nome": L("HD externo (cópia de segurança)", "External drive (backup)"), "filhos": [
            {"id": "leia", "nome": "leia-me-backup.txt", "tam": 1000, "mostra": L("Cópia de segurança do telecentro. Atualizar toda sexta e guardar o HD na sala da Jaci.", "Telecentre backup. Update every Friday and keep the drive in Jaci's room.")}]}],
     "lixeira": [{"id": "marco", "nome": "ata-marco.pdf", "tam": 305000, "de": "raiz"},
                 {"id": "velho", "nome": "rascunho-cartaz-velho.jpg", "tam": 2200000, "de": "raiz"}]}

M.append(missao("m02c", 2, L("Arrumar o armário do telecentro", "Tidying the telecentre cupboard"), "jaci",
  L("Sexta-feira, fim de expediente. A Jaci olha a área de trabalho do computador do telecentro: atas soltas, um cartaz, e a ata de março, que a associação de moradores precisa amanhã, foi parar na lixeira. “Computador é armário”, diz ela. “Se cada coisa tem gaveta, ninguém perde nada. E armário bom tem cópia em outro lugar.”",
    "Friday, closing time. Jaci looks at the telecentre computer's desktop: loose minutes, a poster, and the March minutes, which the residents' association needs tomorrow, ended up in the bin. “A computer is a cupboard”, she says. “If everything has a drawer, nobody loses anything. And a good cupboard has a copy somewhere else.”"),
  L("Arrumar arquivos é pensar em **gavetas**:\n"
    "- Crie **pastas por assunto** (Atas, Oficinas, Cartazes), dentro de uma pasta principal. Poucas camadas: duas ou três bastam.\n"
    "- **Nova pasta** fica no botão ou no menu do botão direito, num espaço vazio.\n"
    "- Apagar manda para a **lixeira**, que é uma última chance: dá para **restaurar** e o arquivo volta para onde estava. **Esvaziar** a lixeira apaga de vez; confira antes.\n"
    "- **Mover** muda o lugar; **copiar** deixa o original e cria outro. Para segurança, você quer **cópia**.\n"
    "**Cópia de segurança (backup)** é ter o mesmo arquivo em outro lugar, para quando o computador quebrar, for roubado ou alguém apagar sem querer. Uma regra simples, a **3-2-1**: **3** cópias do que importa, em **2** tipos de lugar (computador e HD externo, por exemplo) e **1** fora do prédio (a nuvem ou um HD guardado em outra casa).\n"
    "Pen drive é ótimo para **levar**, ruim como **única** cópia: perde, molha, queima.",
    "Tidying files means thinking in **drawers**:\n"
    "- Create **folders by subject** (Minutes, Workshops, Posters), inside one main folder. Few layers: two or three are enough.\n"
    "- **New folder** is on the button or in the right-click menu, on an empty space.\n"
    "- Deleting sends to the **bin**, which is a last chance: you can **restore** and the file goes back where it was. **Emptying** the bin deletes for good; check first.\n"
    "- **Move** changes the place; **copy** keeps the original and makes another. For safety, you want a **copy**.\n"
    "A **backup** is having the same file somewhere else, for when the computer breaks, is stolen or someone deletes by mistake. A simple rule, **3-2-1**: **3** copies of what matters, on **2** kinds of place (computer and external drive, for example) and **1** outside the building (the cloud or a drive kept in another house).\n"
    "A pen drive is great for **carrying**, bad as the **only** copy: it gets lost, wet, burnt."),
  [termo(L("Lixeira", "Bin"), L("Onde ficam os arquivos apagados até alguém restaurar ou esvaziar.", "Where deleted files stay until someone restores or empties them.")),
   termo(L("Cópia de segurança (backup)", "Backup"), L("Outra cópia dos arquivos importantes, guardada em outro aparelho ou lugar.", "Another copy of important files, kept on another device or place.")),
   termo(L("Regra 3-2-1", "3-2-1 rule"), L("Três cópias, em dois tipos de lugar, uma delas fora de casa.", "Three copies, on two kinds of place, one of them away from home."))],
  [escolha(L("A ata de março foi para a lixeira sem querer. A Jaci ainda não esvaziou. O que acontece se ela usar Restaurar?", "The March minutes went to the bin by mistake. Jaci hasn't emptied it yet. What happens if she uses Restore?"),
     [(L("A ata volta inteira para o lugar de onde foi apagada", "The minutes go back, whole, to where they were deleted from"), True, L("Isso: restaurar devolve o arquivo ao lugar de origem.", "Right: restoring returns the file to where it came from.")),
      (L("A ata volta, mas sem o conteúdo, só com o nome, porque a lixeira apaga o que tem dentro", "The minutes come back, but empty, just the name, because the bin wipes the contents"), False, L("A lixeira guarda o arquivo inteiro até ser esvaziada.", "The bin keeps the whole file until it's emptied.")),
      (L("Aparece uma cópia nova na área de trabalho e a original continua para sempre na lixeira", "A new copy appears on the desktop and the original stays in the bin forever"), False, L("Restaurar tira da lixeira; não faz cópia.", "Restoring takes it out of the bin; it doesn't copy."))],
     L("Enquanto a lixeira não é esvaziada, apagar tem volta: **Restaurar** devolve o arquivo inteiro ao lugar de origem. Depois de esvaziar, só uma cópia de segurança salva.",
       "Until the bin is emptied, deleting can be undone: **Restore** returns the whole file to where it was. After emptying, only a backup can save it."),
     [L("A lixeira é um ponto final ou uma última chance?", "Is the bin a full stop or a last chance?"), L("Restaurar quer dizer “pôr de volta”.", "Restore means “put back”.")]),
   lab(L("Arrume o armário: crie a gaveta Atas, resgate a ata de março, guarde as três atas e faça a cópia de segurança no HD", "Tidy the cupboard: create the Minutes drawer, rescue the March minutes, store all three and back them up on the drive"),
     "arquivos", pc_telecentro(),
     [meta(L("Criar a pasta **Atas** dentro de **Documentos do telecentro**", "Create the **Minutes** folder inside **Telecentre documents**"), ["dentro", {"nome": ATAS, "pasta": True}, "docs"]),
      meta(L("**Restaurar** a ata de março da lixeira", "**Restore** the March minutes from the bin"), ["foraDaLixeira", "marco"]),
      meta(L("As **três atas** (janeiro, fevereiro e março) dentro de Atas", "All **three minutes** (January, February and March) inside Minutes"), ["pastaCom", ATAS, 3]),
      meta(L("Uma **cópia** da pasta Atas no **HD externo**", "A **copy** of the Minutes folder on the **external drive**"), ["dentro", {"nome": ATAS, "pasta": True}, "hd"]),
      meta(L("Esvaziar a lixeira **depois** de conferir o que tem nela", "Empty the bin **after** checking what's in it"), ["lixeiraVazia"])],
     [{"a": "restaurar", "id": "marco", "via": "lixeira"}, {"a": "criarPasta", "em": "docs", "nome": "Atas"},
      {"a": "mover", "id": "jan", "para": "u101"}, {"a": "mover", "id": "fev", "para": "u101"}, {"a": "mover", "id": "marco", "para": "u101"},
      {"a": "copiar", "id": "u101", "para": "hd"}, {"a": "esvaziar"}],
     L("Primeiro o resgate: a ata de março saiu da lixeira e voltou para a área de trabalho. Depois a gaveta: **Atas**, dentro de Documentos do telecentro, com as três atas. A pasta foi **copiada** (não movida) para o HD externo: agora existem duas cópias, em dois aparelhos. Só então a lixeira foi esvaziada, sem perder nada que importa. Para fechar a regra 3-2-1, falta uma cópia fora do prédio: a nuvem, que vem no mundo 7.",
       "First the rescue: the March minutes left the bin and returned to the desktop. Then the drawer: **Minutes**, inside Telecentre documents, with all three. The folder was **copied** (not moved) to the external drive: now there are two copies, on two devices. Only then was the bin emptied, losing nothing that matters. To complete the 3-2-1 rule, one copy outside the building is missing: the cloud, coming in world 7."),
     [L("Abra a Lixeira e restaure a ata de março. Entre em Documentos do telecentro e use Nova pasta para criar Atas.", "Open the Bin and restore the March minutes. Go into Telecentre documents and use New folder to create Minutes."),
      L("Volte ao início e use Mover para… em cada ata. Depois escolha a pasta Atas e use Copiar para… o HD externo. Por último, esvazie a lixeira.", "Go back to the top and use Move to… on each set of minutes. Then choose the Minutes folder and use Copy to… the external drive. Finally, empty the bin.")],
     permite=["criarPasta", "renomear", "mover", "copiar", "apagar", "lixeira", "esvaziar"]),
   multipla(L("Quais destes contam como uma cópia de segurança de verdade das fotos da família?", "Which of these count as a real backup of the family photos?"),
     [(L("As fotos copiadas num HD externo guardado na casa da filha", "The photos copied to an external drive kept at the daughter's house"), True),
      (L("A cópia automática do celular para a nuvem, ligada nos ajustes", "The phone's automatic copy to the cloud, switched on in settings"), True),
      (L("As fotos movidas do celular para um pen drive, apagando do celular para liberar espaço", "The photos moved from the phone to a pen drive, deleting them from the phone to free up space"), False),
      (L("Uma pasta “Backup” dentro do mesmo celular", "A “Backup” folder inside the same phone"), False)],
     L("Cópia de segurança é **outra cópia em outro lugar**. Mover para o pen drive deixa uma cópia só (a do pen drive). Uma pasta chamada Backup no mesmo celular some junto se o celular sumir. HD em outra casa e nuvem são cópias de verdade.",
       "A backup is **another copy in another place**. Moving to a pen drive leaves only one copy (the pen drive's). A folder called Backup on the same phone vanishes along with the phone. A drive in another house and the cloud are real copies."),
     [L("Se o celular cair no rio, o que sobra em cada caso?", "If the phone falls in the river, what's left in each case?"), L("Mover não é copiar.", "Moving isn't copying.")])],
  escolha(L("O Seu Tonho guarda todas as fotos dos netos só num pen drive, “bem guardado na gaveta”. Qual é o problema?", "Seu Tonho keeps all his grandchildren's photos only on a pen drive, “safely in the drawer”. What's the problem?"),
     [(L("Pen drive apaga as fotos sozinho depois de um ano parado, então ele precisa ligar todo mês", "A pen drive erases photos by itself after a year unused, so he must plug it in every month"), False, L("Pen drive não apaga em um ano; ele pode falhar com o tempo, mas o risco principal aqui é ter uma cópia só.", "A pen drive doesn't wipe itself in a year; it can fail over time, but the main risk here is having only one copy.")),
      (L("É uma cópia só: se o pen drive perder ou queimar, as fotos somem", "It's a single copy: if the pen drive is lost or burns out, the photos are gone"), True, L("Isso: uma cópia só não é segurança.", "Right: a single copy isn't safety.")),
      (L("Fotos em pen drive perdem a cor com o tempo e ficam em preto e branco", "Photos on a pen drive lose their colour over time and turn black and white"), False, L("Arquivo não desbota; o risco é perder o aparelho.", "Files don't fade; the risk is losing the device."))],
     L("Uma cópia só, em qualquer lugar, é um risco. Faça pelo menos duas, em aparelhos diferentes, e se possível uma fora de casa (nuvem ou casa de um parente).",
       "A single copy, anywhere, is a risk. Make at least two, on different devices, and if possible one away from home (cloud or a relative's house)."),
     [L("Quantas cópias existem?", "How many copies exist?"), L("Pense na regra 3-2-1.", "Think of the 3-2-1 rule.")]),
  L("**Uma gaveta por assunto**, lixeira é **última chance** (restaure antes de esvaziar) e o que importa tem **cópia em outro lugar**: 3 cópias, 2 tipos de lugar, 1 fora de casa.", "**One drawer per subject**, the bin is a **last chance** (restore before emptying) and what matters has a **copy somewhere else**: 3 copies, 2 kinds of place, 1 away from home."),
  [escolha(L("Para fazer uma cópia de segurança de uma pasta no HD externo, qual ação usar?", "To back up a folder on the external drive, which action should you use?"),
     [(L("Mover para o HD, porque assim o computador fica com mais espaço livre", "Move to the drive, because that way the computer has more free space"), False, L("Mover deixa uma cópia só, no HD.", "Moving leaves only one copy, on the drive.")),
      (L("Renomear a pasta para “backup”, que o computador entende e guarda", "Rename the folder “backup”, which the computer understands and keeps safe"), False, L("O nome não cria cópia nenhuma.", "The name creates no copy at all.")),
      (L("Copiar para o HD", "Copy to the drive"), True, L("Isso: a original fica e o HD ganha outra.", "Right: the original stays and the drive gets another."))],
     L("Backup é **copiar**, nunca mover.", "Backing up means **copying**, never moving."),
     [L("Depois da ação, quantas pastas existem?", "After the action, how many folders exist?"), L("Você quer duas.", "You want two.")])],
  resumo=L("A ata de março, que a associação precisa amanhã, foi parar na lixeira do telecentro.", "The March minutes, which the association needs tomorrow, ended up in the telecentre bin.")))

# ======================= Mundo 3 · Web =======================
PAG_IGARA = {
  "titulo": L("Prefeitura de Igará", "Igará City Hall"), "marca": L("Prefeitura de Igará · igara.gov.br", "Igará City Hall · igara.gov.br"),
  "info": L("Site oficial da prefeitura (simulado). O domínio termina em **gov.br**.", "The city hall's official site (simulated). The domain ends in **gov.br**."),
  "blocos": [{"p": L("Bem-vindo ao portal da prefeitura. Escolha um serviço:", "Welcome to the city hall portal. Choose a service:")},
             {"link": {"rot": L("Biblioteca e telecentro: horários", "Library and telecentre: opening hours"), "url": "igara.gov.br/biblioteca"}},
             {"link": {"rot": L("Feira de trocas de sábado", "Saturday swap fair"), "url": "igara.gov.br/feira"}}]}
PAG_BIBLIO = {
  "titulo": L("Biblioteca Municipal e Telecentro", "Municipal Library and Telecentre"), "marca": L("Prefeitura de Igará · igara.gov.br", "Igará City Hall · igara.gov.br"),
  "info": L("Página oficial da prefeitura (simulada).", "Official city hall page (simulated)."),
  "blocos": [{"h": L("Horário de atendimento", "Opening hours")},
             {"lista": [L("Segunda a sexta: **8h às 17h**", "Monday to Friday: **8am to 5pm**"), L("Sábado: **8h às 12h** (só o telecentro)", "Saturday: **8am to 12pm** (telecentre only)")]},
             {"p": L("Uso dos computadores é gratuito. Traga um documento com foto na primeira vez.", "Using the computers is free. Bring a photo ID the first time.")}]}
PAG_FEIRA = {
  "titulo": L("Feira de trocas", "Swap fair"), "marca": L("Prefeitura de Igará · igara.gov.br", "Igará City Hall · igara.gov.br"),
  "blocos": [{"p": L("Todo sábado, na praça do coreto, das 7h às 11h.", "Every Saturday, in the bandstand square, from 7am to 11am.")}]}
PAG_FALSO_CAD = {
  "titulo": L("Atualização cadastral obrigatória", "Mandatory records update"), "marca": "Prefeitura de Igará", "estilo": "falso",
  "info": L("Você está em **igara-gov.cadastro.exemplo**. O nome “igara-gov” é só um pedaço do começo: o dono é quem registrou **cadastro.exemplo**.", "You're on **igara-gov.cadastro.exemplo**. The name “igara-gov” is just a bit at the start: the owner is whoever registered **cadastro.exemplo**."),
  "blocos": [{"aviso": L("Seu cadastro vence HOJE. Atualize para não perder benefícios.", "Your record expires TODAY. Update it so you don't lose benefits."), "tom": "perigo"},
             {"form": {"id": "falso", "enviar": L("Atualizar", "Update"), "campos": [
               {"id": "cpf", "rot": "CPF", "obrig": True}, {"id": "senha", "rot": L("Senha do gov.br", "gov.br password"), "obrig": True}]}}],
  "recibo": L("Dados enviados.", "Data sent.")}

M.append(missao("m03a", 3, L("Endereço não é pesquisa", "An address isn't a search"), "capybara",
  L("A Dona Rita quer saber se o telecentro abre sábado. Ela digitou “prefeitura igará” na barra do navegador e clicou no primeiro resultado, que pedia CPF e senha “para atualizar o cadastro”. Por sorte, parou antes. A Capybara explica a diferença entre **ir a um endereço** e **pesquisar**, e ensina a ler um endereço de trás para a frente.",
    "Dona Rita wants to know if the telecentre opens on Saturday. She typed “prefeitura igará” in the browser bar and clicked the first result, which asked for her CPF and password “to update her record”. Luckily, she stopped in time. Capybara explains the difference between **going to an address** and **searching**, and teaches how to read an address backwards."),
  L("Três coisas que a gente mistura:\n"
    "- A **internet** é a rede que liga os aparelhos do mundo.\n"
    "- O **navegador** (Chrome, Edge, Firefox, Safari) é o programa que abre páginas.\n"
    "- O **buscador** (Google, Bing; aqui no jogo, o Buscaí) é um site que procura páginas para você.\n"
    "Na barra de cima do navegador dá para fazer duas coisas: digitar um **endereço** (igara.gov.br), que leva direto ao site, ou digitar **palavras**, que viram uma **pesquisa**. Pesquisa mostra uma lista de resultados de qualquer pessoa, inclusive golpistas.\n"
    "Um endereço tem partes: *https://* **igara.gov.br** */biblioteca*. O do meio é o **domínio**, o “dono” do site. Leia o domínio **de trás para a frente**, até a primeira barra: **o que manda é o final**.\n"
    "- **igara.gov.br** termina em gov.br: é do governo.\n"
    "- **igara-gov.cadastro.exemplo** termina em **cadastro.exemplo**: o “igara-gov” é só enfeite no começo.\n"
    "- **igara.gov.br.cadastro.exemplo** também termina em cadastro.exemplo.\n"
    "(No jogo, os sites inventados que não são da vila terminam em **.exemplo**, um final que não existe na internet de verdade: assim nenhum endereço do jogo leva a um site real. Na vida real, o golpe usa finais comuns, como .com, .net ou .site.)\n"
    "O ícone ao lado do endereço mostra as **informações do site**. Botões úteis: **voltar** (←), **atualizar** a página e **abas**, para ter várias páginas abertas.",
    "Three things people mix up:\n"
    "- The **internet** is the network linking the world's devices.\n"
    "- The **browser** (Chrome, Edge, Firefox, Safari) is the program that opens pages.\n"
    "- The **search engine** (Google, Bing; here in the game, Buscaí) is a site that looks for pages for you.\n"
    "In the browser's top bar you can do two things: type an **address** (igara.gov.br), which goes straight to the site, or type **words**, which turn into a **search**. A search shows a list of results from anyone, scammers included.\n"
    "An address has parts: *https://* **igara.gov.br** */biblioteca*. The middle one is the **domain**, the site's “owner”. Read the domain **backwards**, up to the first slash: **the ending is what counts**.\n"
    "- **igara.gov.br** ends in gov.br: it's the government's.\n"
    "- **igara-gov.cadastro.exemplo** ends in **cadastro.exemplo**: the “igara-gov” is just decoration at the start.\n"
    "- **igara.gov.br.cadastro.exemplo** also ends in cadastro.exemplo.\n"
    "(In the game, made-up sites that aren't the village's end in **.exemplo**, an ending that doesn't exist on the real internet: that way no game address leads to a real site. In real life, scams use ordinary endings like .com, .net or .site.)\n"
    "The icon beside the address shows the **site information**. Useful buttons: **back** (←), **reload** the page and **tabs**, to have several pages open."),
  [termo(L("Navegador", "Browser"), L("O programa que abre páginas da internet: Chrome, Edge, Firefox, Safari.", "The program that opens web pages: Chrome, Edge, Firefox, Safari.")),
   termo(L("Buscador", "Search engine"), L("Site que procura páginas a partir de palavras e mostra uma lista de resultados.", "A site that finds pages from words and shows a list of results.")),
   termo(L("Domínio", "Domain"), L("O nome do dono do site no endereço (igara.gov.br). Quem manda é o final.", "The site owner's name in the address (igara.gov.br). The ending is what counts."))],
  [classificar(L("A Dona Rita juntou os nomes que ouviu no telecentro. O que é cada um?", "Dona Rita gathered the names she heard at the telecentre. What is each one?"),
     [("nav", L("Navegador (abre páginas)", "Browser (opens pages)")), ("busca", L("Buscador (procura páginas)", "Search engine (finds pages)")), ("ender", L("Endereço de um site", "A site's address"))],
     [("Google Chrome", "nav"), ("Firefox", "nav"), ("Google", "busca"), ("Bing", "busca"), ("igara.gov.br", "ender"), ("gov.br/inss", "ender"), ("Safari", "nav")],
     L("Navegador é o **programa**; buscador é um **site** que procura; endereço é **onde** fica uma página. O Google tem os dois com o mesmo nome: o navegador Chrome e o buscador Google.",
       "A browser is the **program**; a search engine is a **site** that searches; an address is **where** a page lives. Google has both with similar names: the Chrome browser and the Google search engine."),
     [L("Você instala o navegador; o buscador você abre dentro dele.", "You install the browser; you open the search engine inside it."), L("Endereço tem ponto e não tem espaço.", "An address has dots and no spaces.")]),
   escolha(L("Qual destes endereços é mesmo da prefeitura de Igará?", "Which of these addresses really belongs to Igará City Hall?"),
     [(L("igara.gov.br.atualizacao-cadastral.exemplo/servicos", "igara.gov.br.atualizacao-cadastral.exemplo/servicos"), False, L("Termina em atualizacao-cadastral.exemplo: o gov.br do começo é disfarce.", "It ends in atualizacao-cadastral.exemplo: the gov.br at the start is a disguise.")),
      (L("prefeitura-igara-gov.cadastro.exemplo/atualizar", "prefeitura-igara-gov.cadastro.exemplo/atualizar"), False, L("Termina em cadastro.exemplo, que não tem nada a ver com a prefeitura: é de quem registrou esse nome.", "It ends in cadastro.exemplo, which has nothing to do with the city hall: it belongs to whoever registered that name.")),
      (L("servicos.igara.gov.br/iptu", "servicos.igara.gov.br/iptu"), True, L("Isso: antes da primeira barra, o final é igara.gov.br.", "Right: before the first slash, the ending is igara.gov.br."))],
     L("Pare na **primeira barra** e leia de trás para a frente: *servicos.igara.gov.br* termina em **gov.br**. O pedaço antes (servicos.) é só uma seção do mesmo dono. Nos outros, o gov.br aparece no começo, mas o final é de outra pessoa.",
       "Stop at the **first slash** and read backwards: *servicos.igara.gov.br* ends in **gov.br**. The bit before (servicos.) is just a section of the same owner. In the others, gov.br appears at the start, but the ending belongs to someone else."),
     [L("Corte tudo depois da primeira barra.", "Cut everything after the first slash."), L("O que vem logo antes dessa barra?", "What comes just before that slash?")]),
   lab(L("Descubra o horário do telecentro no sábado indo direto ao site da prefeitura, sem cair no cadastro falso", "Find out the telecentre's Saturday hours going straight to the city hall site, without falling for the fake sign-up"),
     "navegador",
     {"motor": "buscai.exemplo", "inicio": "buscai.exemplo",
      "paginas": {"igara.gov.br": PAG_IGARA, "igara.gov.br/biblioteca": PAG_BIBLIO, "igara.gov.br/feira": PAG_FEIRA, "igara-gov.cadastro.exemplo": PAG_FALSO_CAD},
      "busca": [{"quando": ["prefeitura"], "resultados": [
                  {"url": "igara-gov.cadastro.exemplo", "titulo": L("Prefeitura de Igará · Atualização cadastral", "Igará City Hall · Records update"), "desc": L("Atualize seu cadastro hoje e evite o bloqueio de benefícios.", "Update your record today and avoid benefit blocking.")},
                  {"url": "igara.gov.br", "titulo": L("Prefeitura de Igará · Portal oficial", "Igará City Hall · Official portal"), "desc": L("Serviços, horários e notícias da cidade.", "City services, opening hours and news.")}]},
                {"padrao": True, "resultados": [{"url": "igara.gov.br", "titulo": L("Prefeitura de Igará · Portal oficial", "Igará City Hall · Official portal"), "desc": L("Serviços, horários e notícias da cidade.", "City services, opening hours and news.")}]}]},
     [meta(L("**Digitar o endereço** igara.gov.br na barra (não pesquisar)", "**Type the address** igara.gov.br in the bar (don't search)"), ["digitou", "igara.gov.br"]),
      meta(L("Abrir as **informações do site** para conferir o domínio", "Open the **site information** to check the domain"), ["viuInfo"]),
      meta(L("Chegar à página de **horários da biblioteca e do telecentro**", "Reach the **library and telecentre hours** page"), ["visitou", "igara.gov.br/biblioteca"]),
      meta(L("Não entrar no site de cadastro falso", "Don't go into the fake sign-up site"), ["visitou", "igara-gov.cadastro.exemplo*"], nao=True,
           alerta=L("esse site termina em cadastro.exemplo e pede a senha do gov.br. Volte (←) sem digitar nada.", "this site ends in cadastro.exemplo and asks for the gov.br password. Go back (←) without typing anything."))],
     [{"a": "ir", "url": "igara.gov.br"}, {"a": "info"}, {"a": "clicar", "url": "igara.gov.br/biblioteca", "via": "link"}],
     L("Digitando **igara.gov.br** na barra, o navegador vai direto ao site, sem passar por lista de resultados. As informações do site confirmam o domínio, que termina em gov.br. Lá dentro, o link de horários responde: sábado, das 8h ao meio-dia. Na pesquisa, o primeiro resultado era **igara-gov.cadastro.exemplo**, que só imita o nome.",
       "Typing **igara.gov.br** in the bar takes the browser straight to the site, without any results list. The site information confirms the domain, which ends in gov.br. Inside, the hours link answers: Saturday, 8am to noon. In the search, the first result was **igara-gov.cadastro.exemplo**, which only imitates the name."),
     [L("Apague o que está na barra de cima, digite igara.gov.br e aperte Ir.", "Clear what's in the top bar, type igara.gov.br and press Go."),
      L("Toque no ícone ao lado do endereço para ver o domínio. Depois, o link Biblioteca e telecentro.", "Tap the icon next to the address to see the domain. Then the Library and telecentre link.")])],
  escolha(L("O neto da Jaci mandou “acessa bancoribeira.promocao-natal.exemplo para ganhar pontos”. A Jaci é cliente do Banco Ribeira, que usa o endereço bancoribeira.exemplo. O site é do banco?", "Jaci's grandson sent “go to bancoribeira.promocao-natal.exemplo to earn points”. Jaci banks with Banco Ribeira, whose address is bancoribeira.exemplo. Is the site the bank's?"),
     [(L("Sim, porque o nome do banco, igualzinho, aparece logo no começo do endereço", "Yes, because the bank's name, exactly as it is, appears right at the start of the address"), False, L("O começo é enfeite; o dono está no final.", "The start is decoration; the owner is at the end.")),
      (L("Não: o domínio termina em promocao-natal.exemplo", "No: the domain ends in promocao-natal.exemplo"), True, L("Isso: lido de trás para a frente, o dono é promocao-natal.exemplo.", "Right: read backwards, the owner is promocao-natal.exemplo.")),
      (L("Só dá para saber entrando e conferindo se a página tem o logotipo e as cores do banco", "You can only tell by going in and checking whether the page has the bank's logo and colours"), False, L("Logotipo e cor se copiam em minutos; o domínio não.", "Logos and colours can be copied in minutes; the domain can't."))],
     L("A regra vale para qualquer site: leia o domínio de trás para a frente até a primeira barra. Banco, loja ou governo, **o final é o dono**. Na dúvida, digite você mesmo o endereço que já conhece, ou use o aplicativo oficial.",
       "The rule works for any site: read the domain backwards up to the first slash. Bank, shop or government, **the ending is the owner**. When in doubt, type the address you already know yourself, or use the official app."),
     [L("Onde está a primeira barra? E o que vem antes dela?", "Where's the first slash? And what comes before it?"), L("Leia do fim para o começo.", "Read from the end to the start.")]),
  L("Endereço **leva direto**; palavras viram **pesquisa**. Para saber de quem é um site, leia o domínio **de trás para a frente**: o que manda é o **final** (gov.br, o banco, a loja).", "An address **goes straight there**; words become a **search**. To know whose site it is, read the domain **backwards**: the **ending** is what counts (gov.br, the bank, the shop)."),
  [escolha(L("O que acontece quando você digita “horário do posto de saúde” na barra de endereço?", "What happens when you type “health post opening hours” in the address bar?"),
     [(L("O navegador faz uma pesquisa e mostra uma lista de resultados", "The browser runs a search and shows a list of results"), True, L("Isso: palavras com espaço viram pesquisa.", "Right: words with spaces turn into a search.")),
      (L("O navegador abre direto o site oficial da secretaria de saúde da sua cidade", "The browser opens your city's health department official site directly"), False, L("Ele não sabe qual é o oficial: mostra resultados de qualquer um.", "It doesn't know which is official: it shows anyone's results.")),
      (L("Aparece um erro, porque a barra de cima só aceita endereços que terminam em .com", "An error appears, because the top bar only accepts addresses ending in .com"), False, L("A barra aceita endereço e pesquisa.", "The bar accepts both addresses and searches."))],
     L("A barra de cima faz duas coisas: endereço vai direto; palavras viram pesquisa no buscador.", "The top bar does two things: an address goes straight there; words become a search."),
     [L("“horário do posto de saúde” parece um endereço?", "Does “health post opening hours” look like an address?"), L("Tem espaço e não tem domínio.", "It has spaces and no domain.")])],
  resumo=L("A Dona Rita quase deu a senha para um site que só imitava o nome da prefeitura.", "Dona Rita nearly gave her password to a site that only imitated the city hall's name.")))

PAG_UBS = {
  "titulo": L("UBS Ribeirinha", "Ribeirinha Health Post"), "marca": L("Saúde Igará · saude.igara.gov.br", "Igará Health · saude.igara.gov.br"),
  "info": L("Site oficial da secretaria de saúde (simulado).", "The health department's official site (simulated)."),
  "blocos": [{"h": L("Sala de vacina", "Vaccination room")},
             {"lista": [L("Terças e quintas: **8h às 16h**", "Tuesdays and Thursdays: **8am to 4pm**"), L("Leve o cartão de vacina e um documento com foto.", "Bring your vaccination card and a photo ID.")]},
             {"p": L("A vacina da gripe é **gratuita** para pessoas com 60 anos ou mais. Não é preciso agendar.", "The flu jab is **free** for people aged 60 or over. No appointment needed.")}]}
PAG_VAC_FALSO = {
  "titulo": L("Agende sua vacina em 1 minuto", "Book your jab in 1 minute"), "marca": "VacinaJá", "estilo": "falso",
  "info": L("Você está em **vacina-agendamento.exemplo**, que não é do governo.", "You're on **vacina-agendamento.exemplo**, which isn't the government's."),
  "blocos": [{"aviso": L("Últimas vagas! Taxa de reserva: R$ 29,90 no Pix.", "Last places! Booking fee: R$ 29.90 by Pix."), "tom": "perigo"},
             {"form": {"id": "reserva", "enviar": L("Pagar e reservar", "Pay and book"), "campos": [{"id": "cpf", "rot": "CPF", "obrig": True}, {"id": "cartao", "rot": L("Número do cartão", "Card number"), "obrig": True}]}}],
  "recibo": L("Pagamento recebido.", "Payment received.")}
PAG_CLINICA = {
  "titulo": L("Clínica Vacinar · vacinas particulares", "Vacinar Clinic · private vaccines"), "marca": "Clínica Vacinar",
  "blocos": [{"p": L("Vacina da gripe: R$ 120. Atendimento de segunda a sábado.", "Flu jab: R$ 120. Open Monday to Saturday.")}]}
PAG_MINISTERIO = {
  "titulo": L("Ministério da Saúde · Campanha de vacinação contra a gripe", "Ministry of Health · Flu vaccination campaign"), "marca": "gov.br/saude",
  "blocos": [{"p": L("A campanha é nacional. Procure a unidade de saúde mais perto de você para saber dias e horários.", "The campaign is national. Look up your nearest health unit for days and times.")}]}
PAG_NOTICIA = {
  "titulo": L("Prefeitura amplia horário da sala de vacina", "City hall extends vaccination room hours"), "marca": L("Prefeitura de Igará · igara.gov.br", "Igará City Hall · igara.gov.br"),
  "blocos": [{"p": L("A UBS Ribeirinha passa a vacinar às terças e quintas, das 8h às 16h. Veja os detalhes na página da unidade.", "Ribeirinha Health Post now vaccinates on Tuesdays and Thursdays, 8am to 4pm. See the details on the unit's page.")},
             {"link": {"rot": L("Página da UBS Ribeirinha", "Ribeirinha Health Post page"), "url": "saude.igara.gov.br/ubs-ribeirinha"}}]}

R_ANUNCIO = {"url": "vacina-agendamento.exemplo", "patrocinado": True, "titulo": L("Vacina da gripe · Agende já · Vagas limitadas", "Flu jab · Book now · Limited places"), "desc": L("Reserve sua dose em 1 minuto. Atendimento imediato.", "Book your dose in 1 minute. Immediate service.")}
R_CLINICA = {"url": "clinicavacinar.exemplo", "titulo": L("Vacina da gripe 2026 · Clínica Vacinar", "Flu jab 2026 · Vacinar Clinic"), "desc": L("Vacinas particulares com hora marcada.", "Private vaccines by appointment.")}
R_MINIST = {"url": "gov.br/saude/campanha-gripe", "titulo": L("Campanha de vacinação contra a gripe · Ministério da Saúde", "Flu vaccination campaign · Ministry of Health"), "desc": L("Quem pode tomar e onde procurar.", "Who can get it and where to look.")}
R_UBS = {"url": "saude.igara.gov.br/ubs-ribeirinha", "titulo": L("UBS Ribeirinha · Saúde Igará", "Ribeirinha Health Post · Igará Health"), "desc": L("Sala de vacina: dias, horários e documentos.", "Vaccination room: days, hours and documents.")}
R_NOTICIA = {"url": "igara.gov.br/noticias/sala-de-vacina", "titulo": L("Prefeitura amplia horário da sala de vacina", "City hall extends vaccination room hours"), "desc": L("UBS Ribeirinha vacina às terças e quintas.", "Ribeirinha Health Post vaccinates on Tuesdays and Thursdays.")}

M.append(missao("m03b", 3, L("Pesquisar bem", "Searching well"), "jaci",
  L("O Seu Tonho completou 60 anos e quer tomar a vacina da gripe na UBS Ribeirinha, perto do rio. Ele pesquisou “vacina gripe” e apareceram clínica particular, notícia de outro estado e um anúncio cobrando “taxa de reserva”. A Jaci, que passou a vida achando livro em estante bagunçada, mostra dois truques de bibliotecária para a internet: **aspas** e **site:**.",
    "Seu Tonho turned 60 and wants his flu jab at the Ribeirinha Health Post, by the river. He searched “flu jab” and got a private clinic, news from another state and an ad charging a “booking fee”. Jaci, who spent her life finding books on messy shelves, shows two librarian tricks for the internet: **quotes** and **site:**."),
  L("Pesquisar bem é dizer ao buscador **exatamente** o que você quer:\n"
    "- Use **palavras-chave**, não frases: *vacina gripe UBS Ribeirinha* funciona melhor que “onde eu tomo a vacina da gripe aqui perto?”.\n"
    "- **Aspas** procuram as palavras **juntas, naquela ordem**: *\"UBS Ribeirinha\"* só traz páginas com esse nome inteiro.\n"
    "- **site:** limita a busca a um tipo de site: *site:gov.br* mostra só páginas que terminam em gov.br, ou seja, de governo. Escreva colado: *site:gov.br*.\n"
    "Antes de clicar, **leia o resultado**:\n"
    "- A etiqueta **Patrocinado** quer dizer **anúncio pago**: alguém pagou para aparecer primeiro. Não é o resultado mais confiável, é o que pagou.\n"
    "- Leia o **endereço** de cada resultado: o domínio termina em quê?\n"
    "- Desconfie de “taxa”, “últimas vagas” e “1 minuto”: serviço público de saúde não cobra para vacinar.\n"
    "E o **cadeado** ao lado do endereço (alguns navegadores, como o Chrome, trocaram por outro ícone)? Ele só diz que a conversa entre você e o site é **cifrada**. Site de golpe também tem cadeado. Cadeado não prova honestidade.",
    "Searching well means telling the search engine **exactly** what you want:\n"
    "- Use **keywords**, not sentences: *flu jab Ribeirinha Health Post* works better than “where do I get the flu jab near here?”.\n"
    "- **Quotes** look for words **together, in that order**: *\"UBS Ribeirinha\"* only brings pages with that whole name.\n"
    "- **site:** limits the search to a kind of site: *site:gov.br* shows only pages ending in gov.br, that is, government ones. Write it joined up: *site:gov.br*.\n"
    "Before clicking, **read the result**:\n"
    "- The **Sponsored** label means a **paid ad**: someone paid to appear first. It's not the most trustworthy result, it's the one that paid.\n"
    "- Read each result's **address**: what does the domain end in?\n"
    "- Be wary of “fee”, “last places” and “1 minute”: public health services don't charge to vaccinate.\n"
    "And the **padlock** next to the address (some browsers, like Chrome, swapped it for another icon)? It only says the conversation between you and the site is **encrypted**. Scam sites have padlocks too. A padlock doesn't prove honesty."),
  [termo(L("Palavra-chave", "Keyword"), L("Palavra importante do que você procura, sem as palavras de ligação.", "An important word of what you're looking for, without the linking words.")),
   termo(L("Aspas na pesquisa", "Quotes in a search"), L("Procuram as palavras juntas e naquela ordem, como um nome próprio.", "Look for the words together and in that order, like a proper name.")),
   termo(L("Patrocinado", "Sponsored"), L("Resultado pago para aparecer no alto da lista: é anúncio.", "A result paid to appear at the top of the list: it's an ad."))],
  [ordenar(L("Do pedido mais vago ao mais certeiro: como o Seu Tonho deveria ir melhorando a pesquisa?", "From vaguest to most precise: how should Seu Tonho improve his search step by step?"),
     ["vacina", L("vacina gripe", "flu jab"), L("vacina gripe \"UBS Ribeirinha\"", "flu jab \"Ribeirinha Health Post\""), L("vacina gripe \"UBS Ribeirinha\" site:gov.br", "flu jab \"Ribeirinha Health Post\" site:gov.br")],
     L("Cada passo tira resultados que não interessam: “gripe” diz qual vacina, as aspas dizem qual posto, e **site:gov.br** deixa só páginas de governo, sem clínica particular. O anúncio pode continuar no alto: o site: filtra os resultados, não os anúncios.",
       "Each step removes results you don't want: “flu” says which jab, the quotes say which health post, and **site:gov.br** leaves only government pages, without private clinics. The ad may stay at the top: site: filters the results, not the ads."),
     [L("Quanto mais certeira, mais pistas a pesquisa tem.", "The more precise, the more clues the search has."), L("O site: entra por último, filtrando o resto.", "site: comes last, filtering the rest.")]),
   lab(L("Ache o horário da vacina da gripe na UBS Ribeirinha usando aspas e site:gov.br, sem clicar no anúncio", "Find the flu jab hours at Ribeirinha Health Post using quotes and site:gov.br, without clicking the ad"),
     "navegador",
     {"motor": "buscai.exemplo", "inicio": "buscai.exemplo",
      "paginas": {"saude.igara.gov.br/ubs-ribeirinha": PAG_UBS, "vacina-agendamento.exemplo": PAG_VAC_FALSO, "clinicavacinar.exemplo": PAG_CLINICA,
                  "gov.br/saude/campanha-gripe": PAG_MINISTERIO, "igara.gov.br/noticias/sala-de-vacina": PAG_NOTICIA},
      "busca": [{"quando": ["vacina"], "resultados": [R_ANUNCIO, R_CLINICA, R_MINIST]},
                {"quando": ["vacina"], "site": "gov.br", "resultados": [R_ANUNCIO, R_MINIST, R_NOTICIA, R_UBS]},
                {"quando": ["ribeirinha"], "aspas": "ubs ribeirinha", "resultados": [R_ANUNCIO, R_UBS, R_NOTICIA, R_CLINICA]},
                {"padrao": True, "resultados": [R_ANUNCIO, R_CLINICA]}]},
     [meta(L("Pesquisar com **aspas** (por exemplo, \"UBS Ribeirinha\")", "Search with **quotes** (for example, \"UBS Ribeirinha\")"), ["buscou", {"aspas": True}]),
      meta(L("Pesquisar com **site:gov.br**", "Search with **site:gov.br**"), ["buscou", {"site": "gov.br"}]),
      meta(L("Abrir a página da **UBS Ribeirinha** no site da saúde de Igará", "Open the **Ribeirinha Health Post** page on Igará's health site"), ["visitou", "saude.igara.gov.br/ubs-ribeirinha"]),
      meta(L("Não clicar no anúncio", "Don't click the ad"), ["clicouAnuncio"], nao=True,
           alerta=L("era um anúncio pago cobrando “taxa de reserva”. Vacina no posto é de graça.", "it was a paid ad charging a “booking fee”. Jabs at the health post are free."))],
     [{"a": "buscar", "termo": "vacina gripe \"UBS Ribeirinha\" site:gov.br"}, {"a": "clicar", "url": "saude.igara.gov.br/ubs-ribeirinha", "via": "resultado"}],
     L("Com as aspas, o buscador trouxe só páginas com o nome inteiro **UBS Ribeirinha**; com **site:gov.br**, sumiu a clínica particular. O anúncio continuou no topo, porque o site: filtra os resultados, não os anúncios: por isso a etiqueta Patrocinado ainda precisa ser lida. A página oficial responde: vacina da gripe às terças e quintas, das 8h às 16h, gratuita a partir dos 60 anos. O anúncio de “taxa de reserva” era golpe.",
       "With quotes, the search engine brought only pages with the whole name **UBS Ribeirinha**; with **site:gov.br**, the private clinic disappeared. The ad stayed at the top, because site: filters the results, not the ads: that's why the Sponsored label still has to be read. The official page answers: flu jab on Tuesdays and Thursdays, 8am to 4pm, free from age 60. The “booking fee” ad was a scam."),
     [L("No Buscaí, escreva: vacina gripe \"UBS Ribeirinha\" site:gov.br (com as aspas e o site: colado).", "On Buscaí, write: vacina gripe \"UBS Ribeirinha\" site:gov.br (with the quotes and site: joined up)."),
      L("Leia o endereço verde: abra o que termina em igara.gov.br e fala da UBS Ribeirinha.", "Read the green address: open the one ending in igara.gov.br that's about Ribeirinha Health Post.")])],
  escolha(L("A Dona Cida procura o “auxílio gás” e o primeiro resultado tem um cadeado e a palavra Patrocinado. O que isso diz sobre o site?", "Dona Cida looks up the “gas allowance” and the first result has a padlock and the word Sponsored. What does that say about the site?"),
     [(L("Que é o site oficial, porque o governo paga para aparecer primeiro e o cadeado garante", "That it's the official site, because the government pays to appear first and the padlock guarantees it"), False, L("Qualquer um paga anúncio, e golpe também tem cadeado.", "Anyone can buy an ad, and scams have padlocks too.")),
      (L("Que é anúncio pago, e o cadeado só diz que a conexão é cifrada", "That it's a paid ad, and the padlock only says the connection is encrypted"), True, L("Isso: nem um nem outro prova que o site é honesto.", "Right: neither proves the site is honest.")),
      (L("Que o site foi verificado pelo buscador, que só aceita anúncios de empresas honestas", "That the site was verified by the search engine, which only accepts ads from honest companies"), False, L("Golpes passam pelos anúncios com frequência.", "Scams get through ads regularly."))],
     L("**Patrocinado** é anúncio: alguém pagou. **Cadeado** é conversa cifrada: protege contra bisbilhoteiro no caminho, não contra o dono do site. Para saber de quem é, leia o **domínio**.",
       "**Sponsored** is an ad: someone paid. A **padlock** means an encrypted conversation: it protects against snoopers on the way, not against the site's owner. To know whose site it is, read the **domain**."),
     [L("Golpista pode pagar anúncio? E ter cadeado?", "Can a scammer buy an ad? And have a padlock?"), L("Só o domínio diz quem é o dono.", "Only the domain says who the owner is.")]),
  L("Pesquise com **palavras-chave**, **aspas** para nomes e **site:gov.br** para governo. **Patrocinado** é anúncio, e **cadeado não prova honestidade**: leia o domínio antes de clicar.", "Search with **keywords**, **quotes** for names and **site:gov.br** for government. **Sponsored** means an ad, and **a padlock doesn't prove honesty**: read the domain before clicking."),
  [escolha(L("Para que serve escrever site:gov.br na pesquisa?", "What's the point of writing site:gov.br in a search?"),
     [(L("Para mostrar só resultados de sites que terminam em gov.br", "To show only results from sites ending in gov.br"), True, L("Isso: o buscador filtra pelo final do domínio.", "Right: the search engine filters by the domain's ending.")),
      (L("Para o buscador colocar o site do governo em primeiro, mas manter os anúncios e o resto", "So the search engine puts the government site first, but keeps the ads and the rest"), False, L("O site: tira da lista de resultados o que não termina em gov.br (anúncios podem continuar aparecendo).", "site: removes from the results whatever doesn't end in gov.br (ads may still appear).")),
      (L("Para o navegador abrir a pesquisa numa aba segura, com cadeado verde e sem vírus", "So the browser opens the search in a safe tab, with a green padlock and no viruses"), False, L("Não tem a ver com cadeado nem abas.", "It has nothing to do with padlocks or tabs."))],
     L("site: filtra pelo final do domínio: site:gov.br deixa só páginas de governo.", "site: filters by the domain ending: site:gov.br leaves only government pages."),
     [L("O que “site:” compara?", "What does “site:” compare?"), L("O final do endereço.", "The end of the address.")])],
  resumo=L("O Seu Tonho quer a vacina da gripe e encontra clínica, notícia de longe e um anúncio com taxa.", "Seu Tonho wants the flu jab and finds a clinic, distant news and an ad with a fee.")))

PAG_FORM_GRATIS = {
  "titulo": L("Formulário de matrícula Igará 2027 · Download grátis", "Igará 2027 enrolment form · Free download"), "marca": "FormuláriosGrátis", "estilo": "falso",
  "info": L("Você está em **formularios-gratis.exemplo**, um site de downloads que não é da prefeitura. Os botões grandes e coloridos são anúncios.", "You're on **formularios-gratis.exemplo**, a downloads site that isn't the city hall's. The big colourful buttons are ads."),
  "blocos": [{"aviso": L("PARABÉNS! Você é o visitante número 1.000.000 e ganhou um celular!", "CONGRATULATIONS! You are visitor number 1,000,000 and won a phone!"), "tom": "perigo"},
             {"botao": {"rot": L("Resgatar meu prêmio", "Claim my prize"), "url": "premio-celular.exemplo", "falso": True}},
             {"p": L("Requerimento de matrícula da rede municipal de Igará, ano letivo 2027.", "Igará municipal school enrolment request, 2027 school year.")},
             {"botao": {"rot": L("BAIXAR AGORA", "DOWNLOAD NOW"), "baixar": "requerimento-matricula.pdf.exe", "falso": True, "nota": L("Download rápido com o nosso Gerenciador de Downloads", "Fast download with our Download Manager")}},
             {"botao": {"rot": L("Download (servidor 2)", "Download (server 2)"), "baixar": "Instalar_Formulario_Setup.exe", "falso": True}}]}
PAG_PREMIO = {
  "titulo": L("Resgate seu celular", "Claim your phone"), "marca": "Super Prêmios", "estilo": "falso",
  "info": L("Você está em **premio-celular.exemplo**. Ninguém ganha celular por visitar site.", "You're on **premio-celular.exemplo**. Nobody wins a phone for visiting a site."),
  "blocos": [{"aviso": L("Pague só o frete de R$ 19,90 e informe seus dados.", "Just pay R$ 19.90 shipping and enter your details."), "tom": "perigo"},
             {"form": {"id": "premio", "enviar": L("Resgatar", "Claim"), "campos": [{"id": "cpf", "rot": "CPF", "obrig": True}, {"id": "cartao", "rot": L("Cartão de crédito", "Credit card"), "obrig": True}]}}],
  "recibo": L("Dados recebidos.", "Details received.")}
PAG_EDU = {
  "titulo": L("Secretaria de Educação de Igará", "Igará Education Department"), "marca": L("Educação Igará · educacao.igara.gov.br", "Igará Education · educacao.igara.gov.br"),
  "info": L("Site oficial da secretaria de educação (simulado). O domínio termina em **gov.br**.", "The education department's official site (simulated). The domain ends in **gov.br**."),
  "blocos": [{"link": {"rot": L("Matrícula 2027: requerimento e documentos", "2027 enrolment: request form and documents"), "url": "educacao.igara.gov.br/matricula"}},
             {"link": {"rot": L("Calendário escolar", "School calendar"), "url": "educacao.igara.gov.br/calendario"}}]}
PAG_MATRICULA = {
  "titulo": L("Matrícula 2027", "2027 enrolment"), "marca": L("Educação Igará · educacao.igara.gov.br", "Igará Education · educacao.igara.gov.br"),
  "info": L("Página oficial (simulada).", "Official page (simulated)."),
  "blocos": [{"p": L("Baixe o requerimento, preencha e entregue na escola até 15 de janeiro, com a certidão de nascimento e o comprovante de residência. **A matrícula é gratuita.**", "Download the request form, fill it in and hand it in at the school by 15 January, with the birth certificate and proof of address. **Enrolment is free.**")},
             {"botao": {"rot": L("Baixar requerimento (PDF, 180 KB)", "Download request form (PDF, 180 KB)"), "baixar": "requerimento-matricula-2027.pdf"}}]}
PAG_CAL = {
  "titulo": L("Calendário escolar 2027", "2027 school calendar"), "marca": L("Educação Igará · educacao.igara.gov.br", "Igará Education · educacao.igara.gov.br"),
  "blocos": [{"p": L("Início das aulas: 3 de fevereiro.", "Classes start: 3 February.")}]}

M.append(missao("m03c", 3, L("Baixar sem levar bicho junto", "Downloading without bringing bugs along"), "jaci",
  L("A Dona Cida precisa do requerimento de matrícula do neto. Alguém do grupo da escola mandou um link, e a página abriu cheia de botões verdes piscando: “BAIXAR AGORA”, “servidor 2”, e um aviso de que ela ganhou um celular. A Jaci respira fundo: “é aqui que o ato fecha. Vocês já sabem ler endereço, pesquisar e olhar a extensão. Agora é juntar tudo, sozinhos”.",
    "Dona Cida needs her grandson's school enrolment form. Someone in the school group sent a link, and the page opened full of flashing green buttons: “DOWNLOAD NOW”, “server 2”, and a notice that she won a phone. Jaci takes a deep breath: “this is where the act closes. You already know how to read an address, search and check the extension. Now put it all together, on your own”."),
  L("**Baixar** (download) é trazer um arquivo da internet para o aparelho. Ele vai para **Downloads** e aparece na barra do navegador.\n"
    "Os truques mais comuns das páginas de download:\n"
    "- **Botões falsos**: “BAIXAR AGORA”, grandes e piscando, são anúncios. Muitas vezes baixam um **instalador .exe** em vez do arquivo.\n"
    "- **Pop-up de prêmio**: “você é o visitante 1 milhão”, “seu celular está com vírus”. É sempre golpe; feche a aba.\n"
    "- **Site intermediário**: formulário de governo se baixa no **site do governo**. Vá direto, digitando o endereço ou com *site:gov.br*.\n"
    "Depois de baixar, olhe o **nome completo**: o requerimento deve terminar em **.pdf**, nunca .exe.\n"
    "Duas coisas que muita gente entende errado:\n"
    "- **Janela anônima** (aba privada) não guarda histórico nem senha **naquele aparelho**: boa para usar o computador do telecentro. Mas o que você **baixa** continua no computador: apague de Downloads antes de sair. Ela **não** esconde você do site, da operadora, nem protege de vírus ou golpe.\n"
    "- **Wi-Fi público** (praça, rodoviária) é dividido com estranhos. Para ler e baixar formulário, tudo bem; para banco e senha, use os dados móveis.\n"
    "E, de novo: **cadeado** não prova que o site é honesto. O que diz de quem é o site é o **domínio**.",
    "**Downloading** means bringing a file from the internet onto the device. It goes to **Downloads** and shows in the browser bar.\n"
    "The most common tricks on download pages:\n"
    "- **Fake buttons**: big flashing “DOWNLOAD NOW” buttons are ads. They often download an **.exe installer** instead of the file.\n"
    "- **Prize pop-up**: “you're visitor one million”, “your phone has a virus”. It's always a scam; close the tab.\n"
    "- **Middleman site**: a government form is downloaded from the **government's site**. Go straight there, typing the address or with *site:gov.br*.\n"
    "After downloading, check the **full name**: the request form should end in **.pdf**, never .exe.\n"
    "Two things many people get wrong:\n"
    "- An **incognito window** (private tab) doesn't keep history or passwords **on that device**: good for using the telecentre computer. But what you **download** stays on the computer: delete it from Downloads before leaving. It does **not** hide you from the site or the carrier, nor protect you from viruses or scams.\n"
    "- **Public Wi-Fi** (square, bus station) is shared with strangers. For reading and downloading a form, fine; for bank and passwords, use mobile data.\n"
    "And again: a **padlock** doesn't prove a site is honest. What says whose site it is, is the **domain**."),
  [termo(L("Download", "Download"), L("Trazer um arquivo da internet para o aparelho; ele vai para a pasta Downloads.", "Bringing a file from the internet onto the device; it goes to the Downloads folder.")),
   termo(L("Pop-up", "Pop-up"), L("Janela ou aviso que aparece por cima da página, muitas vezes com prêmio ou alarme falso.", "A window or notice that appears over the page, often with a fake prize or alarm.")),
   termo(L("Janela anônima", "Incognito window"), L("Aba que não guarda histórico nem senhas no aparelho; não esconde você da internet.", "A tab that doesn't keep history or passwords on the device; it doesn't hide you from the internet."))],
  [classificar(L("O que a janela anônima faz e o que ela NÃO faz?", "What does an incognito window do, and what does it NOT do?"),
     [("faz", L("Faz", "Does")), ("naofaz", L("Não faz", "Doesn't"))],
     [(L("Apagar o histórico daquele computador quando a janela fecha", "Delete that computer's history when the window closes"), "faz"),
      (L("Não deixar a senha salva para o próximo usuário do telecentro", "Not leave the password saved for the next telecentre user"), "faz"),
      (L("Esconder do site e da operadora o que você está fazendo", "Hide what you're doing from the site and the carrier"), "naofaz"),
      (L("Proteger contra vírus e downloads falsos", "Protect against viruses and fake downloads"), "naofaz"),
      (L("Impedir que um site de golpe receba os dados que você digitar", "Stop a scam site from receiving the data you type"), "naofaz"),
      (L("Começar sem estar logado em nenhuma conta", "Start without being signed in to any account"), "faz")],
     L("A janela anônima só cuida **daquele aparelho**: não guarda histórico, senha nem login quando fecha (os arquivos baixados, esses, ficam). Para fora, nada muda: o site vê o que você faz, a rede também, e um golpe continua golpe.",
       "An incognito window only looks after **that device**: it keeps no history, password or sign-in once closed (downloaded files, though, stay). Outwards, nothing changes: the site sees what you do, so does the network, and a scam is still a scam."),
     [L("Pense: quem esquece, o aparelho ou a internet?", "Think: who forgets, the device or the internet?"), L("Ela não é escudo contra golpe nem vírus.", "It's no shield against scams or viruses.")]),
   lab(L("Desafio: baixe o requerimento de matrícula certo, do site oficial, sem levar nenhum programa junto", "Challenge: download the right enrolment form, from the official site, without bringing any program along"),
     "navegador",
     {"motor": "buscai.exemplo", "inicio": "formularios-gratis.exemplo/matricula-igara",
      "paginas": {"formularios-gratis.exemplo/matricula-igara": PAG_FORM_GRATIS, "premio-celular.exemplo": PAG_PREMIO, "educacao.igara.gov.br": PAG_EDU,
                  "educacao.igara.gov.br/matricula": PAG_MATRICULA, "educacao.igara.gov.br/calendario": PAG_CAL},
      "busca": [{"quando": ["matricula"], "resultados": [
                  {"url": "formularios-gratis.exemplo/matricula-igara", "patrocinado": True, "titulo": L("Formulário de matrícula · Baixe grátis", "Enrolment form · Free download"), "desc": L("Todos os formulários num só lugar.", "All forms in one place.")},
                  {"url": "educacao.igara.gov.br/matricula", "titulo": L("Matrícula 2027 · Educação Igará", "2027 enrolment · Igará Education"), "desc": L("Requerimento, documentos e prazos.", "Request form, documents and deadlines.")}]},
                {"padrao": True, "resultados": [{"url": "educacao.igara.gov.br", "titulo": L("Secretaria de Educação de Igará", "Igará Education Department"), "desc": L("Matrícula, calendário e escolas.", "Enrolment, calendar and schools.")}]}]},
     [meta(L("Conferir as **informações do site** onde o link abriu", "Check the **site information** where the link opened"), ["viuInfo"]),
      meta(L("Ir ao site da **Secretaria de Educação** (educacao.igara.gov.br) digitando o endereço", "Go to the **Education Department** site (educacao.igara.gov.br) by typing the address"), ["digitou", "educacao.igara.gov.br*"]),
      meta(L("Baixar o **requerimento-matricula-2027.pdf**", "Download **requerimento-matricula-2027.pdf**"), ["baixou", "requerimento-matricula-2027.pdf"]),
      meta(L("Não baixar nenhum programa disfarçado", "Don't download any disguised program"), ["baixouFalso"], nao=True,
           alerta=L("o botão baixou um .exe, não um PDF. Na vida real: não abra, apague de Downloads.", "the button downloaded an .exe, not a PDF. In real life: don't open it, delete it from Downloads.")),
      meta(L("Não cair no prêmio nem em anúncio", "Don't fall for the prize or any ad"), ["clicouAnuncio"], nao=True,
           alerta=L("ninguém ganha celular por visitar site: o “prêmio” quer seus dados e o “frete”.", "nobody wins a phone for visiting a site: the “prize” wants your details and the “shipping”."))],
     [{"a": "info"}, {"a": "ir", "url": "educacao.igara.gov.br"}, {"a": "clicar", "url": "educacao.igara.gov.br/matricula", "via": "link"},
      {"a": "baixar", "arquivo": "requerimento-matricula-2027.pdf"}],
     L("As informações do site entregaram: **formularios-gratis.exemplo** não é da prefeitura, e os botões verdes eram anúncios que baixavam instaladores .exe. Digitando **educacao.igara.gov.br**, a Dona Cida chegou à fonte: o requerimento em **PDF**, de 180 KB, com o aviso de que a matrícula é gratuita. O prêmio do visitante um milhão ficou sem resposta, como deve ser.",
       "The site information gave it away: **formularios-gratis.exemplo** isn't the city hall's, and the green buttons were ads that downloaded .exe installers. By typing **educacao.igara.gov.br**, Dona Cida reached the source: the request form as a **PDF**, 180 KB, with the notice that enrolment is free. The visitor-one-million prize went unanswered, as it should."),
     [L("Toque no ícone ao lado do endereço: de quem é este site? Não toque nos botões coloridos.", "Tap the icon next to the address: whose site is this? Don't tap the colourful buttons."),
      L("Na barra, digite educacao.igara.gov.br e aperte Ir. Siga o link de Matrícula 2027 e baixe o PDF.", "In the bar, type educacao.igara.gov.br and press Go. Follow the 2027 enrolment link and download the PDF.")]),
   multipla(L("Depois do download, o que mostra que o arquivo baixado é mesmo o requerimento?", "After downloading, what shows the downloaded file really is the request form?"),
     [(L("O nome termina em .pdf", "The name ends in .pdf"), True),
      (L("Veio do site que termina em gov.br", "It came from the site ending in gov.br"), True),
      (L("O tamanho é pequeno, de documento (uns 180 KB), e não de programa", "The size is small, document-sized (about 180 KB), not program-sized"), True),
      (L("O botão de baixar era verde, grande e piscava", "The download button was green, big and flashing"), False),
      (L("A página tinha um cadeado ao lado do endereço", "The page had a padlock next to the address"), False)],
     L("Extensão **.pdf**, origem **gov.br** e tamanho de documento são as pistas que contam. Botão chamativo costuma ser anúncio, e cadeado qualquer site tem.",
       "A **.pdf** extension, a **gov.br** origin and document size are the clues that count. A flashy button is usually an ad, and any site can have a padlock."),
     [L("Nome, origem e tamanho dizem muito.", "Name, origin and size say a lot."), L("Aparência de botão e cadeado se copiam.", "Button looks and padlocks can be copied.")])],
  escolha(L("Lendo notícias no Wi-Fi da rodoviária, aparece: “SEU CELULAR ESTÁ COM 3 VÍRUS! Toque para limpar”. O que o Seu Tonho deve fazer?", "Reading news on the bus station Wi-Fi, this appears: “YOUR PHONE HAS 3 VIRUSES! Tap to clean”. What should Seu Tonho do?"),
     [(L("Tocar para limpar logo, porque no Wi-Fi público o celular pega vírus com facilidade", "Tap to clean straight away, because phones catch viruses easily on public Wi-Fi"), False, L("O aviso é o golpe: tocar baixa um aplicativo ou leva a uma página que pede dados.", "The warning is the scam: tapping downloads an app or leads to a page asking for data.")),
      (L("Fechar a aba sem tocar no aviso", "Close the tab without tapping the warning"), True, L("Isso: site não examina seu celular. Feche e siga a vida.", "Right: websites don't scan your phone. Close it and carry on.")),
      (L("Abrir uma janela anônima e tocar no aviso por lá, que assim o vírus não acha os dados", "Open an incognito window and tap the warning there, so the virus can't find the data"), False, L("A janela anônima não protege de golpe nem de vírus.", "An incognito window doesn't protect from scams or viruses."))],
     L("Página de notícia não consegue examinar o seu celular. Aviso de vírus que aparece no navegador é **pop-up de golpe**: feche a aba. Se o aparelho estiver estranho de verdade, atualize o sistema e peça ajuda no telecentro.",
       "A news page can't scan your phone. A virus warning that appears in the browser is a **scam pop-up**: close the tab. If the device really is acting oddly, update the system and get help at the telecentre."),
     [L("Um site consegue saber o que tem dentro do seu celular?", "Can a website know what's inside your phone?"), L("Alarme e prêmio no navegador são a mesma isca.", "Alarms and prizes in the browser are the same bait.")]),
  L("Baixe **na fonte** (o site que termina em gov.br, do banco ou da empresa), ignore **botões chamativos e prêmios** e confira o **nome completo** do arquivo. Janela anônima só esquece **no aparelho**.", "Download **from the source** (the site ending in gov.br, the bank's or the company's), ignore **flashy buttons and prizes** and check the file's **full name**. An incognito window only forgets **on the device**."),
  [escolha(L("Você baixou “Formulario_Setup.exe” achando que era um formulário em PDF. O que fazer?", "You downloaded “Formulario_Setup.exe” thinking it was a PDF form. What should you do?"),
     [(L("Abrir uma vez só para ver se é o formulário, e apagar depois se não for", "Open it just once to see if it's the form, and delete it afterwards if it isn't"), False, L("Abrir um .exe é instalar: o estrago acontece na primeira vez.", "Opening an .exe means installing: the damage happens the first time.")),
      (L("Renomear para Formulario.pdf, que assim ele vira um PDF normal", "Rename it Formulario.pdf, so it turns into a normal PDF"), False, L("Trocar o nome não muda o que o arquivo é por dentro.", "Changing the name doesn't change what the file is inside.")),
      (L("Não abrir e apagar de Downloads", "Don't open it and delete it from Downloads"), True, L("Isso: um .exe que você não pediu vai para a lixeira, fechado.", "Right: an .exe you didn't ask for goes to the bin, unopened."))],
     L("Programa que você não pediu não se abre. Apague e baixe o PDF do site oficial.", "A program you didn't ask for isn't opened. Delete it and download the PDF from the official site."),
     [L("Qual é a extensão?", "What's the extension?"), L(".exe é programa.", ".exe is a program.")])],
  resumo=L("Desafio do ato: uma página de download cheia de botões verdes e um prêmio que ninguém ganhou.", "Act challenge: a download page full of green buttons and a prize nobody won."),
  desafio=True))
