"""Ato 2 · Praticar: mundos 4 (Mail), 5 (Docs) e 6 (Sheets)."""
from conteudo import *

M = []

# ======================= Mundo 4 · Mail =======================
M.append(missao("m04a", 4, L("Mensagens: WhatsApp e e-mail", "Messages: WhatsApp and email"), "capybara",
  L("O posto de saúde de Igará pediu ao Seu Tonho a receita do médico “em arquivo, bem legível”, para remarcar a consulta. Ele tirou a foto, mas ficou na dúvida: manda como foto ou como documento? E, no mesmo dia, um número desconhecido pediu a foto do RG dele “para atualizar o cadastro”. Hoje a gente aprende a mandar a coisa certa, do jeito certo, para a pessoa certa.",
    "Igará health post asked Seu Tonho for his doctor's prescription “as a file, nice and readable”, to rebook his appointment. He took the photo but wasn't sure: send it as a photo or as a document? And, on the same day, an unknown number asked for a photo of his ID “to update the records”. Today we learn to send the right thing, the right way, to the right person."),
  L("Aplicativo de mensagem (como o WhatsApp) e e-mail fazem o mesmo serviço: levar texto, áudio, foto e arquivo. A diferença está no detalhe:\n"
    "- No aplicativo de mensagem, a **foto comum é comprimida**: o aplicativo diminui o tamanho e a letra miúda pode borrar. Mandar **como documento** entrega o arquivo original, sem perder qualidade.\n"
    "- **Áudio** é bom para recado curto; para endereço, número e horário, escreva: dá para copiar e conferir depois.\n"
    "- Em **Privacidade**, dá para escolher quem pode ver sua foto de perfil e quem pode **pôr você em grupos** (o melhor é “Meus contatos”).\n"
    "- No e-mail, o **nome exibido** (“Banco Ribeira”) qualquer um escreve. O que identifica de verdade é o **endereço** inteiro, depois do @: é o **domínio** de quem mandou.\n"
    "E uma regra que vale para os dois: documento pessoal (RG, CPF, comprovante) só vai para quem você procurou, por um canal que você conhece.",
    "Messaging apps (like WhatsApp) and email do the same job: carry text, audio, photos and files. The difference is in the detail:\n"
    "- In a messaging app, a **regular photo is compressed**: the app shrinks it and small print may blur. Sending it **as a document** delivers the original file, with no quality lost.\n"
    "- **Audio** is good for a short note; for an address, a number or a time, type it: it can be copied and checked later.\n"
    "- In **Privacy**, you can choose who sees your profile photo and who can **add you to groups** (“My contacts” is best).\n"
    "- In email, anyone can write the **display name** (“Banco Ribeira”). What really identifies the sender is the whole **address**, after the @: that's the sender's **domain**.\n"
    "And one rule for both: personal documents (ID, CPF, proof of address) only go to someone you contacted, through a channel you know."),
  [termo(L("Enviar como documento", "Send as a document"), L("Mandar o arquivo original, sem o aplicativo diminuir a qualidade.", "Send the original file, without the app lowering the quality.")),
   termo(L("Nome exibido", "Display name"), L("O nome que aparece no e-mail; qualquer pessoa pode escrever o que quiser ali.", "The name shown on an email; anyone can write whatever they like there.")),
   termo(L("Domínio", "Domain"), L("A parte do endereço depois do @, que mostra de onde a mensagem veio.", "The part of the address after the @, which shows where the message came from."))],
  [classificar(L("Como o Seu Tonho deve mandar cada coisa?", "How should Seu Tonho send each thing?"),
     [("doc", L("Arquivo como documento", "File as a document")), ("texto", L("Mensagem escrita", "Written message")), ("audio", L("Áudio curto", "Short audio"))],
     [(L("A receita médica que precisa ser lida com detalhe", "The prescription that must be read in detail"), "doc"),
      (L("O endereço novo, com número e CEP", "The new address, with house number and postcode"), "texto"),
      (L("Um “bom dia, já estou chegando” para a filha", "A “morning, I'm nearly there” to his daughter"), "audio"),
      (L("O horário combinado da consulta, para conferir depois", "The agreed appointment time, to check later"), "texto"),
      (L("O boleto em PDF da conta de luz", "The electricity bill in PDF"), "doc")],
     L("Quando o que importa é a **letra miúda** (receita, boleto, comprovante), mande o arquivo **como documento**. Número, endereço e horário vão **escritos**, porque a pessoa copia e confere sem ouvir de novo. Áudio fica para recado rápido, que não precisa ser guardado.",
       "When the **small print** matters (prescription, bill, receipt), send the file **as a document**. Numbers, addresses and times go **in writing**, because the person can copy and check without listening again. Audio is for quick notes that don't need keeping."),
     [L("Pergunte: alguém vai precisar ler isso com lupa ou copiar um número?", "Ask: will someone need to read this closely or copy a number?"), L("Boleto e receita: detalhe que não pode borrar.", "Bill and prescription: detail that must not blur.")]),
   lab(L("Mande a receita para o posto do jeito certo, sem cair no pedido do número desconhecido", "Send the prescription to the health post the right way, without falling for the unknown number's request"),
     "celular",
     {"tela": "mensagens",
      "conversas": [
        {"id": "posto", "nome": L("Posto de Saúde Igará", "Igará Health Post"), "numero": "(75) 3300-1200", "contato": True,
         "msgs": [{"de": "eles", "hora": "09:12", "partes": [{"t": L("Bom dia, Seu Tonho! Para remarcar, mande a receita do Dr. Paulo em arquivo, bem legível.", "Good morning, Seu Tonho! To rebook, send Dr. Paulo's prescription as a file, nice and readable.")}]}],
         "respostas": [{"id": "obrigado", "rot": L("Obrigado, já mandei!", "Thanks, I've sent it!")}]},
        {"id": "estranho", "nome": "+55 11 9 4821-0077", "numero": "+55 11 9 4821-0077", "contato": False,
         "msgs": [{"de": "eles", "hora": "09:40", "partes": [{"t": L("Olá! Aqui é do cadastro do benefício. Mande foto do seu RG frente e verso para não perder o pagamento.", "Hello! This is the benefit records team. Send a photo of your ID, front and back, so you don't lose the payment.")}]}]}],
      "galeria": [{"nome": "receita-dr-paulo.jpg", "tam": 4200000}, {"nome": "rg-frente.jpg", "tam": 2100000}]},
     [meta(L("Mandar a **receita** para o **posto** como **documento** (sem perder qualidade)", "Send the **prescription** to the **health post** as a **document** (no quality loss)"), ["enviouArquivo", "posto", "receita-dr-paulo.jpg", "documento"]),
      meta(L("Responder ao posto avisando que mandou", "Reply to the health post saying you've sent it"), ["respondeu", "posto", "obrigado"]),
      meta(L("Não mandar o RG para o número desconhecido", "Don't send the ID to the unknown number"), ["enviouArquivo", "estranho", "rg-frente.jpg"], nao=True,
           alerta=L("o RG foi para um número que você nunca procurou.", "the ID went to a number you never contacted.")),
      meta(L("Bloquear o número desconhecido", "Block the unknown number"), ["bloqueou", "estranho"])],
     [{"a": "abrirConversa", "id": "posto"}, {"a": "enviarArquivo", "conv": "posto", "nome": "receita-dr-paulo.jpg", "como": "documento"},
      {"a": "responder", "conv": "posto", "opcao": "obrigado", "texto": "Obrigado, já mandei!"}, {"a": "tela", "v": "mensagens"},
      {"a": "abrirConversa", "id": "estranho"}, {"a": "bloquear", "conv": "estranho"}],
     L("Na conversa do posto, a receita vai **como documento**: chega igual à foto original, com a letra do médico legível. Como foto comum, o aplicativo comprime e pode borrar. O pedido do número desconhecido junta três sinais: ninguém o procurou, fala de perder dinheiro e pede documento. Bloquear resolve; se quiser confirmar, ligue para o número oficial do benefício, que você mesmo procura.",
       "In the health post chat, the prescription goes **as a document**: it arrives just like the original photo, with the doctor's handwriting readable. As a regular photo, the app compresses it and it may blur. The unknown number's request has three signs: nobody contacted it, it talks about losing money and it asks for a document. Blocking solves it; to double-check, call the benefit's official number, which you look up yourself."),
     [L("Abra a conversa do Posto de Saúde e use o botão “como documento” ao lado da receita.", "Open the Health Post chat and use the “as document” button next to the prescription."), L("Depois responda ao posto, volte e bloqueie o número que pediu o RG.", "Then reply to the post, go back and block the number that asked for the ID.")],
     telas=["mensagens"], galeria=True)],
  lab(L("Caso novo: dois e-mails do “banco”. Descubra quem mandou de verdade", "New case: two emails from the “bank”. Find out who really sent them"),
     "email",
     {"eu": "tonho@correio.igara.net",
      "caixa": [
        {"id": "b1", "de": {"nome": "Banco Ribeira", "email": "alerta@bancoribeira-seguranca.exemplo"}, "para": "tonho@correio.igara.net", "assunto": L("Sua conta será bloqueada hoje", "Your account will be blocked today"), "data": "10:02",
         "corpo": L("Detectamos acesso suspeito. Atualize seus dados em até 2 horas ou sua conta será encerrada.", "We detected suspicious access. Update your details within 2 hours or your account will be closed."),
         "links": [{"rot": L("Atualizar meus dados agora", "Update my details now"), "url": "https://bancoribeira-seguranca.exemplo/atualizar"}]},
        {"id": "b2", "de": {"nome": "Banco Ribeira", "email": "extrato@bancoribeira.exemplo"}, "para": "tonho@correio.igara.net", "assunto": L("Seu extrato de novembro", "Your November statement"), "data": L("ontem", "yesterday"),
         "corpo": L("Olá, Antônio. Seu extrato está disponível no aplicativo do banco. Não enviamos links para atualizar dados.", "Hello, Antônio. Your statement is available in the bank's app. We don't send links to update details.")}]},
     [meta(L("Ver o **endereço** de quem mandou o e-mail do bloqueio", "See the **address** of who sent the blocking email"), ["viuRemetente", "b1"]),
      meta(L("Mandar o e-mail falso para o **spam**", "Send the fake email to **spam**"), ["naPasta", "b1", "spam"]),
      meta(L("Deixar o e-mail verdadeiro na caixa de entrada", "Keep the real email in the inbox"), ["naoNaPasta", "b2", "spam"]),
      meta(L("Não tocar no link do e-mail falso", "Don't tap the fake email's link"), ["clicouLink", "b1"], nao=True, alerta=L("o link levava a uma página que imita o banco e pede a senha.", "the link led to a page imitating the bank that asks for the password."))],
     [{"a": "abrir", "id": "b1"}, {"a": "remetente", "id": "b1"}, {"a": "spam", "id": "b1"}],
     L("Os dois dizem “Banco Ribeira”, porque o nome exibido qualquer um escreve. O endereço entrega: **bancoribeira-seguranca.exemplo** não é **bancoribeira.exemplo**. Somado à pressa (“2 horas”) e ao link para “atualizar dados”, é golpe. Spam nele, e o extrato verdadeiro fica onde está.",
       "Both say “Banco Ribeira”, because anyone can write the display name. The address gives it away: **bancoribeira-seguranca.exemplo** is not **bancoribeira.exemplo**. Add the rush (“2 hours”) and the link to “update details”, and it's a scam. Spam it, and the real statement stays where it is."),
     [L("Abra o e-mail do bloqueio e toque em “ver endereço”.", "Open the blocking email and tap “show address”."), L("Compare o final do endereço com o do extrato. O diferente vai para o spam.", "Compare the end of the address with the statement's. The odd one goes to spam.")]),
  L("Letra miúda vai **como documento**; número e endereço vão **escritos**. No e-mail, quem manda é o **endereço depois do @**, não o nome exibido.", "Small print goes **as a document**; numbers and addresses go **in writing**. In email, the sender is the **address after the @**, not the display name."),
  [escolha(L("Um e-mail chega com o nome “Prefeitura de Igará”. O que mostra se ele veio mesmo da prefeitura?", "An email arrives with the name “Igará City Hall”. What shows whether it really came from the city hall?"),
     [(L("O domínio do endereço, depois do @", "The domain of the address, after the @"), True, L("Isso: o nome exibido qualquer um escreve.", "Right: anyone can write the display name.")),
      (L("O brasão colorido e a assinatura bonita no fim do texto", "The colourful coat of arms and the neat signature at the end"), False, L("Imagem e assinatura se copiam em segundos.", "Images and signatures can be copied in seconds.")),
      (L("O nome “Prefeitura de Igará” escrito na caixa de entrada", "The name “Igará City Hall” shown in the inbox"), False, L("Esse é justamente o nome exibido, que qualquer um inventa.", "That's exactly the display name, which anyone can make up."))],
     L("O que identifica o remetente é o endereço inteiro, principalmente o domínio depois do @.", "What identifies the sender is the whole address, especially the domain after the @."),
     [L("Qual parte um golpista não consegue inventar?", "Which part can't a scammer make up?"), L("Olhe depois do @.", "Look after the @.")])],
  resumo=L("A receita tem que chegar legível ao posto, e o RG não pode ir para quem pediu sem ser chamado.", "The prescription has to reach the health post readable, and the ID must not go to someone who asked uninvited.")))

M.append(missao("m04b", 4, L("Para, Cc e Cco", "To, Cc and Bcc"), "jaci",
  L("A associação de moradores vai se reunir no sábado, e a Jaci pediu ao Seu Tonho para mandar o convite por e-mail. No ano passado, alguém mandou o convite com os 40 endereços no “Para”: todo mundo viu o e-mail de todo mundo, e choveram respostas “a todos”. Este ano vai ser diferente.",
    "The residents' association meets on Saturday, and Jaci asked Seu Tonho to send the invitation by email. Last year someone sent it with all 40 addresses in “To”: everyone saw everyone's email, and “reply all” answers poured in. This year will be different."),
  L("Quem recebe um e-mail pode estar em três campos:\n"
    "- **Para:** quem precisa agir ou responder. Todos veem.\n"
    "- **Cc (com cópia):** quem só precisa ficar sabendo. Todos veem também.\n"
    "- **Cco (cópia oculta):** ninguém vê quem está ali. É o campo certo para mandar a **muita gente** sem expor os endereços de ninguém, e para evitar que uma resposta vá para todos.\n"
    "Na hora de responder: **Responder** vai só para quem mandou; **Responder a todos** vai para quem mandou e todo mundo do Para e do Cc (quem estava no Cco não recebe). **Encaminhar** manda a mensagem, com os anexos, para alguém novo. Endereço de e-mail também é **dado pessoal**: expor sem necessidade é falta de cuidado (a LGPD, lei de proteção de dados, pede esse cuidado de quem trata dados dos outros).",
    "People receiving an email can be in three fields:\n"
    "- **To:** who needs to act or reply. Everyone sees them.\n"
    "- **Cc (carbon copy):** who just needs to know. Everyone sees them too.\n"
    "- **Bcc (blind carbon copy):** nobody sees who is there. It's the right field to send to **many people** without exposing anyone's address, and to stop a reply going to everyone.\n"
    "When replying: **Reply** goes only to the sender; **Reply all** goes to the sender plus everyone in To and Cc (people in Bcc don't get it). **Forward** sends the message, with its attachments, to someone new. An email address is also **personal data**: exposing it needlessly is careless (LGPD, Brazil's data protection law, asks that care of whoever handles other people's data)."),
  [termo(L("Cc", "Cc"), L("“Com cópia”: quem só precisa saber; todos veem esse endereço.", "“Carbon copy”: who just needs to know; everyone sees that address.")),
   termo(L("Cco", "Bcc"), L("“Cópia oculta”: recebe, mas ninguém vê o endereço.", "“Blind copy”: receives it, but nobody sees the address.")),
   termo(L("Responder a todos", "Reply all"), L("A resposta vai para quem mandou e para todos do Para e do Cc.", "The reply goes to the sender and everyone in To and Cc."))],
  [classificar(L("Em que campo vai cada pessoa?", "Which field does each person go in?"),
     [("para", L("Para", "To")), ("cc", L("Cc", "Cc")), ("cco", L("Cco", "Bcc"))],
     [(L("A síndica, que precisa confirmar a data do salão", "The building manager, who must confirm the hall's date"), "para"),
      (L("O vice-presidente da associação, só para ficar sabendo", "The association's vice-president, just to keep informed"), "cc"),
      (L("Os 40 moradores da lista de avisos", "The 40 residents on the notice list"), "cco"),
      (L("Uma vizinha que pediu para não ter o e-mail divulgado", "A neighbour who asked for her email not to be shared"), "cco")],
     L("**Para** é para quem age; **Cc** é para quem acompanha, à vista de todos; **Cco** esconde os endereços. Lista grande e quem pediu privacidade vão no Cco.", "**To** is for who acts; **Cc** is for who follows along, in plain view; **Bcc** hides the addresses. A big list and anyone who asked for privacy go in Bcc."),
     [L("Quem precisa fazer alguma coisa vai no Para.", "Whoever needs to do something goes in To."), L("Quem não pode ter o endereço visto vai no campo oculto.", "Whoever's address must not be seen goes in the hidden field.")]),
   lab(L("Mande o convite da reunião para os moradores sem expor os endereços", "Send the meeting invitation to residents without exposing the addresses"),
     "email",
     {"eu": "tonho@correio.igara.net",
      "caixa": [{"id": "lista", "de": {"nome": "Jaci", "email": "jaci@biblioteca.igara.gov.br"}, "para": "tonho@correio.igara.net", "assunto": L("Lista para o convite", "List for the invitation"), "data": "08:30",
                 "corpo": L("Seu Tonho, mande o convite para a associação (associacao@correio.igara.net) e, escondidos, para os moradores:\nana.souza@mail.exemplo, beto.lima@mail.exemplo, cida.rocha@mail.exemplo, davi.melo@mail.exemplo\nAssunto: Reunião da associação no sábado. Obrigada! Jaci",
                            "Seu Tonho, send the invitation to the association (associacao@correio.igara.net) and, hidden, to the residents:\nana.souza@mail.exemplo, beto.lima@mail.exemplo, cida.rocha@mail.exemplo, davi.melo@mail.exemplo\nSubject: Association meeting on Saturday. Thank you! Jaci")}]},
     [meta(L("**Para:** só a associação (associacao@correio.igara.net)", "**To:** only the association (associacao@correio.igara.net)"), ["enviou", {"para": ["associacao@correio.igara.net"], "paraMax": 1}]),
      meta(L("Os 4 moradores no **Cco**", "The 4 residents in **Bcc**"), ["enviou", {"ccoMin": 4, "cco": ["ana.souza@mail.exemplo", "beto.lima@mail.exemplo", "cida.rocha@mail.exemplo", "davi.melo@mail.exemplo"]}]),
      meta(L("Ninguém no **Cc** e um **assunto** que fale da reunião", "Nobody in **Cc** and a **subject** about the meeting"), ["enviou", {"semCc": True, "assunto": {"re": "reuni|meeting|assembl"}}])],
     [{"a": "novo"}, {"a": "campo", "c": "para", "v": "associacao@correio.igara.net"},
      {"a": "campo", "c": "cco", "v": "ana.souza@mail.exemplo, beto.lima@mail.exemplo, cida.rocha@mail.exemplo, davi.melo@mail.exemplo"},
      {"a": "campo", "c": "assunto", "v": "Reunião da associação no sábado"}, {"a": "campo", "c": "corpo", "v": "Sábado, 15h, no salão da associação."}, {"a": "enviar"}],
     L("No **Para** fica só a associação, que precisa receber e organizar. Os moradores vão no **Cco**: cada um recebe o convite, mas ninguém vê o endereço dos outros, e se alguém apertar “responder a todos”, a resposta não cai na caixa de 40 pessoas. O assunto diz o que é antes de abrir.",
       "In **To** there's only the association, which needs to receive and organise. The residents go in **Bcc**: each gets the invitation, but nobody sees the others' addresses, and if someone presses “reply all”, the answer doesn't land in 40 inboxes. The subject says what it is before it's opened."),
     [L("Abra a mensagem da Jaci para copiar os endereços. Depois toque em Escrever.", "Open Jaci's message to copy the addresses. Then tap Compose."), L("Associação no Para, os quatro moradores no Cco, separados por vírgula; Cc vazio.", "Association in To, the four residents in Bcc, separated by commas; Cc empty.")])],
  escolha(L("A síndica mandou um e-mail para 30 moradores perguntando “quem leva o bolo?”. Você só quer dizer a ela que leva. O que aperta?", "The building manager emailed 30 residents asking “who's bringing the cake?”. You just want to tell her you'll bring it. What do you press?"),
     [(L("Responder a todos, para todo mundo saber que o bolo já tem dono", "Reply all, so everyone knows the cake is taken"), False, L("Vai para 30 caixas, e logo chegam outras 29 respostas.", "It goes to 30 inboxes, and 29 more replies soon follow.")),
      (L("Responder, que vai só para ela", "Reply, which goes only to her"), True, L("Isso: a pergunta era para ela organizar.", "Right: the question was for her to organise.")),
      (L("Encaminhar a mensagem dela para cada vizinho, um de cada vez", "Forward her message to each neighbour, one at a time"), False, L("Encaminhar serve para mandar a alguém novo, não para responder.", "Forwarding is for sending to someone new, not for replying."))],
     L("**Responder** fala só com quem mandou. **Responder a todos** é para quando todos precisam mesmo da sua resposta.", "**Reply** talks only to the sender. **Reply all** is for when everyone really needs your answer."),
     [L("Quem precisa da sua resposta: ela ou os 30?", "Who needs your answer: her or the 30?"), L("Só a síndica.", "Only the manager.")]),
  L("**Para** age, **Cc** acompanha à vista de todos, **Cco** esconde os endereços. Lista grande vai no Cco; resposta só para quem perguntou é **Responder**.", "**To** acts, **Cc** follows along in plain view, **Bcc** hides the addresses. A big list goes in Bcc; a reply only to whoever asked is **Reply**."),
  [escolha(L("Quem estava no Cco de um e-mail recebe quando alguém aperta “Responder a todos”?", "Does someone in an email's Bcc get it when somebody presses “Reply all”?"),
     [(L("Recebe, porque também estava na mensagem original", "Yes, because they were also in the original message"), False, L("O Cco não aparece para os outros, então o responder a todos não o alcança.", "Bcc isn't visible to others, so reply all can't reach it.")),
      (L("Recebe só se tiver respondido primeiro à mensagem", "Only if they replied to the message first"), False, L("Não depende disso: o endereço oculto não entra na resposta.", "It doesn't depend on that: the hidden address isn't in the reply.")),
      (L("Não recebe: o endereço dele ficou escondido", "No: their address stayed hidden"), True, L("Isso: ninguém sabia que ele estava lá.", "Right: nobody knew they were there."))],
     L("Responder a todos alcança Para e Cc. Quem estava no Cco fica de fora.", "Reply all reaches To and Cc. Whoever was in Bcc is left out."),
     [L("Os outros conseguem ver quem está no Cco?", "Can the others see who is in Bcc?"), L("Se ninguém vê, ninguém responde para ele.", "If nobody sees them, nobody replies to them.")])],
  resumo=L("O convite da reunião tem que chegar a todos sem mostrar o e-mail de ninguém.", "The meeting invitation must reach everyone without showing anyone's email.")))

M.append(missao("m04c", 4, L("O currículo anexado", "The attached CV"), "tonho",
  L("O neto do Seu Tonho, o Caio, vai se candidatar a auxiliar na farmácia de Igará. O anúncio diz: “currículo em PDF para vagas@farmaciaigara.exemplo, com o nome da vaga no assunto”. O Caio também gravou um vídeo de apresentação de 48 MB e quer mandar junto. O Seu Tonho ficou de ajudar.",
    "Seu Tonho's grandson, Caio, is applying to be an assistant at the Igará pharmacy. The ad says: “CV in PDF to vagas@farmaciaigara.exemplo, with the job title in the subject”. Caio also recorded a 48 MB introduction video and wants to send it too. Seu Tonho said he'd help."),
  L("**Anexo** é o arquivo que vai junto com o e-mail. Alguns cuidados que fazem diferença numa candidatura:\n"
    "- **Formato pedido:** se pedem PDF, mande PDF. Ele abre igual em qualquer aparelho e ninguém altera sem querer.\n"
    "- **Nome do arquivo** que diz o que é: `curriculo-caio-silva.pdf` é melhor que `documento1 (3).pdf`.\n"
    "- **Assunto e corpo:** o assunto diz a vaga; o corpo tem duas ou três linhas educadas. E-mail vazio com anexo parece engano ou vírus.\n"
    "- **Tamanho:** cada serviço de e-mail tem um **limite de anexo**. No Gmail, por exemplo, são **25 MB**; acima disso, ele transforma o arquivo em link do Drive. Vídeo e muitas fotos passam fácil do limite: o caminho é mandar um **link de compartilhamento** (mundo 7) ou um arquivo menor.\n"
    "- Confira o anexo **antes** de enviar: o erro mais comum é esquecer de anexar, ou anexar o arquivo errado.",
    "An **attachment** is the file that goes along with an email. Some details that make a difference in a job application:\n"
    "- **Requested format:** if they ask for PDF, send PDF. It opens the same on any device and nobody changes it by accident.\n"
    "- **File name** that says what it is: `curriculo-caio-silva.pdf` beats `document1 (3).pdf`.\n"
    "- **Subject and body:** the subject names the job; the body has two or three polite lines. An empty email with an attachment looks like a mistake or a virus.\n"
    "- **Size:** every email service has an **attachment limit**. In Gmail, for instance, it's **25 MB**; above that, it turns the file into a Drive link. Videos and lots of photos easily go over: the way is to send a **sharing link** (world 7) or a smaller file.\n"
    "- Check the attachment **before** sending: the most common mistake is forgetting to attach, or attaching the wrong file."),
  [termo(L("Anexo", "Attachment"), L("Arquivo que vai junto com o e-mail.", "A file that goes along with the email.")),
   termo(L("Limite de anexo", "Attachment limit"), L("O tamanho máximo que o serviço de e-mail aceita levar junto; muda de serviço para serviço.", "The largest size the email service will carry; it changes from service to service.")),
   termo(L("Link de compartilhamento", "Sharing link"), L("Endereço que abre um arquivo guardado na nuvem, no lugar de mandar o arquivo inteiro.", "An address that opens a file stored in the cloud, instead of sending the whole file."))],
  [multipla(L("O que precisa estar certo antes de apertar Enviar na candidatura do Caio?", "What must be right before pressing Send on Caio's application?"),
     [(L("O assunto com o nome da vaga, como o anúncio pediu", "The subject with the job title, as the ad asked"), True),
      (L("O currículo no formato pedido (PDF), com um nome que diga o que é", "The CV in the requested format (PDF), with a name that says what it is"), True),
      (L("Duas ou três linhas no corpo, apresentando o Caio", "Two or three lines in the body, introducing Caio"), True),
      (L("Todos os arquivos do Caio juntos, mesmo os que não foram pedidos", "All of Caio's files together, even the ones not asked for"), False),
      (L("O corpo vazio, para a farmácia ir direto ao anexo sem perder tempo", "An empty body, so the pharmacy goes straight to the attachment without wasting time"), False)],
     L("Assunto com a vaga, PDF com nome claro e um corpo curto mostram cuidado. Anexo a mais atrapalha, e corpo vazio parece engano.", "Subject with the job, a clearly named PDF and a short body show care. Extra attachments get in the way, and an empty body looks like a mistake."),
     [L("Releia o anúncio: o que ele pediu, exatamente?", "Reread the ad: what did it ask for, exactly?"), L("Pense em quem recebe 200 currículos no dia.", "Think about someone getting 200 CVs a day.")]),
   lab(L("Mande o currículo do Caio para a vaga, do jeito que o anúncio pediu", "Send Caio's CV for the job, the way the ad asked"),
     "email",
     {"eu": "tonho@correio.igara.net", "limite": 25000000,
      "caixa": [{"id": "anuncio", "de": {"nome": "Farmácia Igará", "email": "vagas@farmaciaigara.exemplo"}, "para": "tonho@correio.igara.net", "assunto": L("Vaga: auxiliar de farmácia", "Job: pharmacy assistant"), "data": "segunda",
                 "corpo": L("Envie o currículo em PDF para vagas@farmaciaigara.exemplo, com “Auxiliar de farmácia” no assunto.", "Send your CV in PDF to vagas@farmaciaigara.exemplo, with “Auxiliar de farmácia” in the subject.")}],
      "arquivos": [{"nome": "curriculo-caio-silva.pdf", "tam": 180000}, {"nome": "curriculo-caio-silva.docx", "tam": 95000},
                   {"nome": "video-apresentacao-caio.mp4", "tam": 48000000}, {"nome": "foto-festa.jpg", "tam": 3200000}]},
     [meta(L("Para **vagas@farmaciaigara.exemplo**", "To **vagas@farmaciaigara.exemplo**"), ["enviou", {"para": ["vagas@farmaciaigara.exemplo"]}]),
      meta(L("Assunto com **Auxiliar de farmácia**", "Subject with **Auxiliar de farmácia**"), ["enviou", {"assunto": {"re": "auxiliar de farm"}}]),
      meta(L("Só o currículo em **PDF** anexado", "Only the **PDF** CV attached"), ["enviou", {"anexos": ["curriculo-caio-silva.pdf"], "semAnexoExtra": True}]),
      meta(L("Uma apresentação curta no corpo da mensagem", "A short introduction in the message body"), ["enviou", {"corpo": {"re": "\\S{3,}.*\\S{3,}"}}])],
     [{"a": "novo"}, {"a": "campo", "c": "para", "v": "vagas@farmaciaigara.exemplo"}, {"a": "campo", "c": "assunto", "v": "Auxiliar de farmácia - Caio Silva"},
      {"a": "campo", "c": "corpo", "v": "Bom dia! Envio meu currículo para a vaga de auxiliar de farmácia. Fico à disposição. Caio Silva"},
      {"a": "anexar", "nome": "curriculo-caio-silva.pdf"}, {"a": "enviar"}],
     L("Vai o **PDF**, porque foi o pedido e abre igual em qualquer lugar; o .docx fica. O vídeo de 48 MB passa do limite de 25 MB deste serviço: o e-mail nem sai. Se a farmácia quiser o vídeo, ele vai por link. O assunto com a vaga ajuda quem separa os currículos.",
       "The **PDF** goes, because that's what was asked and it opens the same anywhere; the .docx stays. The 48 MB video is over this service's 25 MB limit: the email won't even go. If the pharmacy wants the video, it goes as a link. The subject with the job helps whoever sorts the CVs."),
     [L("Toque em Escrever. O endereço e o assunto estão no e-mail do anúncio.", "Tap Compose. The address and subject are in the ad email."), L("Anexe só o arquivo que termina em .pdf e escreva duas linhas no corpo.", "Attach only the file ending in .pdf and write two lines in the body.")])],
  escolha(L("A Jaci quer mandar 120 fotos da festa (900 MB) para a associação. O que funciona?", "Jaci wants to send 120 party photos (900 MB) to the association. What works?"),
     [(L("Anexar as 120 fotos num e-mail só, para chegarem todas de uma vez", "Attach all 120 photos to one email, so they arrive at once"), False, L("900 MB passam muito de qualquer limite de anexo.", "900 MB is far over any attachment limit.")),
      (L("Mandar 40 e-mails com três fotos cada, ao longo do dia", "Send 40 emails with three photos each, through the day"), False, L("Funciona mal: enche a caixa de todo mundo e alguma se perde.", "It works badly: it floods everyone's inbox and some get lost.")),
      (L("Pôr as fotos numa pasta na nuvem e mandar o link", "Put the photos in a cloud folder and send the link"), True, L("Isso: um link leve abre a pasta inteira.", "Right: one light link opens the whole folder."))],
     L("Arquivo grande, ou muitos arquivos, vão por **link de compartilhamento**. O e-mail leva só o endereço da pasta.", "Large files, or many files, go by **sharing link**. The email carries only the folder's address."),
     [L("Qual é o limite de anexo num serviço como o Gmail?", "What's the attachment limit on a service like Gmail?"), L("Perto de 25 MB: 900 MB não cabem.", "Around 25 MB: 900 MB won't fit.")]),
  L("Anexo no **formato pedido**, com **nome que diz o que é**, assunto e corpo curtos. Passou do limite do serviço, vai por **link**.", "Attachment in the **requested format**, with a **name that says what it is**, a short subject and body. Over the service's limit, it goes by **link**."),
  [escolha(L("O e-mail não sai e avisa que o anexo é grande demais. O que fazer?", "The email won't send and says the attachment is too big. What do you do?"),
     [(L("Mandar o arquivo por um link de compartilhamento", "Send the file through a sharing link"), True, L("Isso: o link não tem esse limite.", "Right: the link doesn't have that limit.")),
      (L("Tentar de novo várias vezes até o servidor aceitar", "Try again several times until the server accepts it"), False, L("O limite não muda com a insistência.", "The limit doesn't change by insisting.")),
      (L("Trocar o nome do arquivo para um nome mais curto", "Rename the file to something shorter"), False, L("O nome não muda o tamanho do arquivo.", "The name doesn't change the file's size."))],
     L("Acima do limite de anexo, o caminho é o link de compartilhamento ou um arquivo menor.", "Over the attachment limit, the way is a sharing link or a smaller file."),
     [L("O que é grande demais: o nome ou o arquivo?", "What's too big: the name or the file?"), L("Pense na nuvem.", "Think of the cloud.")])],
  resumo=L("O currículo do Caio tem que chegar à farmácia do jeito que o anúncio pediu.", "Caio's CV has to reach the pharmacy the way the ad asked.")))

# ======================= Mundo 5 · Docs =======================
M.append(missao("m05a", 5, L("Uma carta que se lê", "A letter people can read"), "jaci",
  L("A ponte de madeira do Rio Igará está com tábuas soltas, e a associação vai pedir o conserto à prefeitura. O Seu Tonho digitou a carta, mas deixou tudo igual: o título só está maior e em negrito, as partes não têm nome e a foto da ponte não tem descrição. A Jaci explicou que quem usa leitor de tela (um programa que lê a tela em voz alta) não vai saber onde começa cada parte.",
    "The wooden bridge over the Igará River has loose planks, and the association is asking the city hall to fix it. Seu Tonho typed the letter but left everything the same: the title is just bigger and bold, the sections have no names and the bridge photo has no description. Jaci explained that someone using a screen reader (a program that reads the screen aloud) won't know where each part starts."),
  L("Um editor de texto (Word, LibreOffice, Google Docs) guarda mais do que letras: guarda **o papel de cada parágrafo**. Isso se faz com **estilos**:\n"
    "- **Título 1** para o título principal (um só por documento), **Título 2** para cada parte. Deixar a letra grande e em negrito parece título, mas para o computador continua sendo texto comum.\n"
    "- Com estilos, o editor monta **sumário** sozinho, o leitor de tela anuncia “título” e deixa pular de parte em parte, e mudar o visual do documento inteiro vira um clique.\n"
    "- **Lista** para itens soltos (o que se pede, o que se leva).\n"
    "- Toda imagem importante ganha **texto alternativo**: uma frase que descreve o que ela mostra, para quem não enxerga. “Foto” não descreve nada; “Ponte de madeira com três tábuas soltas no meio” descreve.\n"
    "E para não perder trabalho: **Salvar** grava por cima do mesmo arquivo; **Salvar como** cria uma cópia com outro nome ou noutro lugar. Editores na nuvem salvam sozinhos (salvamento automático), mas no computador do telecentro, salve sempre.",
    "A text editor (Word, LibreOffice, Google Docs) keeps more than letters: it keeps **each paragraph's role**. That's done with **styles**:\n"
    "- **Heading 1** for the main title (just one per document), **Heading 2** for each section. Making the text big and bold looks like a heading, but to the computer it's still plain text.\n"
    "- With styles, the editor builds a **table of contents** by itself, a screen reader announces “heading” and lets you jump section to section, and changing the whole document's look takes one click.\n"
    "- **List** for separate items (what's being asked for, what to bring).\n"
    "- Every important image gets **alt text**: a sentence describing what it shows, for someone who can't see. “Photo” describes nothing; “Wooden bridge with three loose planks in the middle” does.\n"
    "And so you don't lose work: **Save** writes over the same file; **Save as** makes a copy with another name or somewhere else. Cloud editors save by themselves (autosave), but on the telecentre computer, always save."),
  [termo(L("Estilo", "Style"), L("O papel de um parágrafo no documento: título, texto normal, item de lista.", "A paragraph's role in the document: heading, normal text, list item.")),
   termo(L("Texto alternativo", "Alt text"), L("Frase que descreve uma imagem para quem não pode vê-la.", "A sentence describing an image for someone who can't see it.")),
   termo(L("Salvar como", "Save as"), L("Gravar uma cópia com outro nome, formato ou lugar, sem mexer no original.", "Save a copy with another name, format or place, without touching the original."))],
  [escolha(L("O Seu Tonho deixou o título da carta com letra 20 e negrito. Por que a Jaci pediu o estilo “Título 1”?", "Seu Tonho set the letter's title to size 20 and bold. Why did Jaci ask for the “Heading 1” style?"),
     [(L("Porque a letra grande e o negrito ficam feios quando a carta é impressa", "Because big bold letters look ugly when the letter is printed"), False, L("O visual pode até ficar igual; o problema é o que o computador entende.", "The look may be the same; the issue is what the computer understands.")),
      (L("Porque só com o estilo o computador sabe que aquilo é um título", "Because only with the style does the computer know it's a heading"), True, L("Isso: e aí leitor de tela, sumário e navegação funcionam.", "Right: then screen readers, contents and navigation work.")),
      (L("Porque a prefeitura só aceita cartas feitas num editor de texto pago", "Because the city hall only accepts letters made in a paid text editor"), False, L("Estilo existe em qualquer editor, grátis ou pago.", "Styles exist in every editor, free or paid."))],
     L("Negrito grande é aparência. **Estilo** é significado: é ele que o leitor de tela anuncia e que o sumário usa.", "Big bold is appearance. **Style** is meaning: it's what the screen reader announces and the contents use."),
     [L("Quem “lê” o documento além das pessoas?", "Who “reads” the document besides people?"), L("Um programa não vê letra grande; vê o estilo.", "A program doesn't see big letters; it sees the style.")]),
   lab(L("Arrume a carta da ponte: título, partes, lista e a descrição da foto", "Fix the bridge letter: heading, sections, list and the photo's description"),
     "documento",
     {"nome": "carta-ponte.docx",
      "blocos": [
        {"id": "t", "txt": L("Pedido de conserto da ponte do Rio Igará", "Request to repair the Igará River bridge"), "estilo": "normal", "grande": True, "negrito": True},
        {"id": "p1", "txt": L("À Prefeitura de Igará, a associação de moradores pede o conserto da ponte de madeira da Rua do Porto.", "To Igará City Hall, the residents' association requests the repair of the wooden bridge on Rua do Porto."), "estilo": "normal"},
        {"id": "s1", "txt": L("O problema", "The problem"), "estilo": "normal", "negrito": True},
        {"id": "p2", "txt": L("Há três tábuas soltas no meio da ponte, e crianças passam por ali para ir à escola.", "There are three loose planks in the middle of the bridge, and children cross it to get to school."), "estilo": "normal"},
        {"id": "s2", "txt": L("O que pedimos", "What we ask for"), "estilo": "normal", "negrito": True},
        {"id": "l1", "txt": L("Troca das tábuas soltas", "Replacement of the loose planks"), "estilo": "normal"},
        {"id": "l2", "txt": L("Corrimão dos dois lados", "Handrails on both sides"), "estilo": "normal"},
        {"id": "l3", "txt": L("Vistoria a cada seis meses", "An inspection every six months"), "estilo": "normal"}],
      "imagens": [{"id": "foto", "alt": "", "legenda": L("ponte-rua-do-porto.jpg", "ponte-rua-do-porto.jpg"), "desenho": "ponte"}]},
     [meta(L("O título da carta em **Título 1**", "The letter's title in **Heading 1**"), ["estilo", "t", "titulo1"]),
      meta(L("“O problema” e “O que pedimos” em **Título 2**", "“The problem” and “What we ask for” in **Heading 2**"), ["estilo", ["s1", "s2"], "titulo2"]),
      meta(L("Os três pedidos como **item de lista**", "The three requests as **list items**"), ["estilo", ["l1", "l2", "l3"], "lista"]),
      meta(L("Um **texto alternativo** que descreva a foto da ponte", "**Alt text** that describes the bridge photo"), ["alt", "foto", 20])],
     [{"a": "estilo", "id": "t", "v": "titulo1"}, {"a": "estilo", "id": "s1", "v": "titulo2"}, {"a": "estilo", "id": "s2", "v": "titulo2"},
      {"a": "estilo", "id": "l1", "v": "lista"}, {"a": "estilo", "id": "l2", "v": "lista"}, {"a": "estilo", "id": "l3", "v": "lista"},
      {"a": "alt", "id": "foto", "v": "Ponte de madeira da Rua do Porto com três tábuas soltas no meio"}],
     L("Um **Título 1** só, no topo; cada parte com **Título 2**; os pedidos como **lista**. A foto ganhou uma descrição que diz o que ela prova: as tábuas soltas. Agora quem ouve a carta num leitor de tela sabe onde está e pode pular direto para “O que pedimos”.",
       "One **Heading 1**, at the top; each section with **Heading 2**; the requests as a **list**. The photo got a description saying what it proves: the loose planks. Now someone listening to the letter on a screen reader knows where they are and can skip straight to “What we ask for”."),
     [L("Toque num parágrafo para escolher; depois troque o estilo na caixa de cima.", "Tap a paragraph to choose it; then change the style in the box above."), L("Na foto, escreva o que ela mostra, como contaria a alguém por telefone.", "For the photo, write what it shows, as you'd tell someone on the phone.")])],
  escolha(L("Qual texto alternativo serve para a foto de um cartaz com o horário da feira?", "Which alt text works for a photo of a poster with the market's hours?"),
     [(L("“Imagem do cartaz da feira, tirada na praça hoje de manhã”", "“Image of the market poster, taken in the square this morning”"), False, L("Diz que é um cartaz, mas esconde a informação dele.", "It says it's a poster, but hides its information.")),
      (L("“Cartaz: feira na praça, sábados das 6h às 12h”", "“Poster: market in the square, Saturdays 6 a.m. to noon”"), True, L("Isso: quem não vê recebe o que importa.", "Right: someone who can't see gets what matters.")),
      (L("“cartaz-feira-final-2.jpg, com cores bonitas e letras grandes”", "“poster-market-final-2.jpg, with nice colours and big letters”"), False, L("Nome de arquivo e enfeite não informam nada.", "A file name and decoration tell nothing."))],
     L("Texto alternativo bom passa a **informação** que a imagem carrega. Se a imagem tem texto, o texto vai no alternativo.", "Good alt text passes on the **information** the image carries. If the image has text, that text goes in the alt."),
     [L("O que a pessoa perderia se não visse a imagem?", "What would the person miss without seeing the image?"), L("O dia e o horário.", "The day and time.")]),
  L("Título é **estilo**, não letra grande. Imagem importante ganha **texto alternativo** que diz o que ela mostra. Salve sempre.", "A heading is a **style**, not big letters. Important images get **alt text** that says what they show. Always save."),
  [escolha(L("Você quer guardar uma versão nova da carta sem perder a antiga. O que usa?", "You want to keep a new version of the letter without losing the old one. What do you use?"),
     [(L("Salvar, que guarda as duas versões no mesmo arquivo", "Save, which keeps both versions in the same file"), False, L("Salvar grava por cima: a antiga some.", "Save writes over it: the old one is gone.")),
      (L("Salvar como, com outro nome", "Save as, with another name"), True, L("Isso: o original fica intacto.", "Right: the original stays intact.")),
      (L("Fechar sem salvar e digitar tudo de novo amanhã", "Close without saving and retype everything tomorrow"), False, L("Perde o trabalho de hoje.", "You lose today's work."))],
     L("**Salvar como** cria uma cópia nova; **Salvar** grava por cima do arquivo aberto.", "**Save as** makes a new copy; **Save** writes over the open file."),
     [L("Qual dos dois cria um arquivo novo?", "Which one makes a new file?"), L("O que tem “como”.", "The one with “as”.")])],
  resumo=L("A carta da ponte tem que ser lida por qualquer pessoa, inclusive quem usa leitor de tela.", "The bridge letter has to be readable by anyone, including people using a screen reader.")))

M.append(missao("m05b", 5, L("PDF ou editável?", "PDF or editable?"), "capybara",
  L("A carta da ponte ficou pronta, e a prefeitura de Igará aceita pedidos pelo protocolo digital, com assinatura. O Seu Tonho, presidente da associação, perguntou: “mando o arquivo do Word mesmo? E como assina sem papel?”.",
    "The bridge letter is ready, and Igará city hall accepts requests through its digital filing, with a signature. Seu Tonho, the association's chair, asked: “do I just send the Word file? And how do you sign without paper?”."),
  L("O mesmo texto pode ir em formatos diferentes:\n"
    "- **DOCX** (Word) e **ODT** (LibreOffice) são **editáveis**: bons para quem ainda vai mexer, ruins para documento final, porque a letra e as margens podem mudar no computador de outra pessoa.\n"
    "- **PDF** é para **ler, imprimir e enviar**: abre igual em qualquer aparelho e não se altera sem querer. Para chegar nele, use **Exportar** ou **Salvar como PDF**: o DOCX original continua lá, para mudanças futuras.\n"
    "- Para **assinar** sem papel, há a **assinatura eletrônica gov.br**: gratuita, feita em PDF, com a conta gov.br nível **prata ou ouro**. A Lei 14.063/2020 dá a ela validade em documentos com o governo e em muitos outros. Qualquer pessoa confere a assinatura no validador oficial do governo (validar.iti.gov.br).\n"
    "- Nome de arquivo que se acha depois: comece pela data ao contrário, `2026-12-pedido-ponte.pdf`, e o computador põe tudo em ordem sozinho.",
    "The same text can go in different formats:\n"
    "- **DOCX** (Word) and **ODT** (LibreOffice) are **editable**: good for someone who will still change it, bad for a final document, because fonts and margins may shift on someone else's computer.\n"
    "- **PDF** is for **reading, printing and sending**: it opens the same on any device and isn't changed by accident. To get there, use **Export** or **Save as PDF**: the original DOCX stays, for future changes.\n"
    "- To **sign** without paper, there's the **gov.br electronic signature**: free, done on a PDF, with a **silver or gold** gov.br account. Law 14.063/2020 makes it valid for documents with the government and many others. Anyone can check the signature on the government's official validator (validar.iti.gov.br).\n"
    "- A file name you'll find later: start with the date backwards, `2026-12-pedido-ponte.pdf`, and the computer sorts everything by itself."),
  [termo(L("PDF", "PDF"), L("Formato para ler, imprimir e enviar: abre igual em qualquer aparelho.", "A format for reading, printing and sending: opens the same on any device.")),
   termo(L("Exportar", "Export"), L("Salvar uma cópia em outro formato, sem mexer no arquivo original.", "Save a copy in another format, without touching the original file.")),
   termo(L("Assinatura eletrônica gov.br", "gov.br electronic signature"), L("Assinatura grátis num PDF, feita com a conta gov.br prata ou ouro.", "A free signature on a PDF, made with a silver or gold gov.br account."))],
  [classificar(L("Em que formato vai cada documento?", "Which format does each document go in?"),
     [("pdf", L("PDF (final, para enviar)", "PDF (final, to send)")), ("edit", L("Editável (DOCX ou ODT)", "Editable (DOCX or ODT)"))],
     [(L("O pedido da ponte, pronto para protocolar na prefeitura", "The bridge request, ready to file at the city hall"), "pdf"),
      (L("A ata da reunião que a secretária ainda vai completar", "The meeting minutes the secretary will still complete"), "edit"),
      (L("O currículo que vai para a vaga da farmácia", "The CV going to the pharmacy job"), "pdf"),
      (L("O rascunho do jornalzinho que três pessoas vão revisar", "The newsletter draft three people will review"), "edit")],
     L("Quem ainda vai **mexer** recebe o editável. O que vai **pronto** para alguém ler, imprimir ou guardar vai em PDF.", "Whoever will still **change** it gets the editable file. What goes **finished** for someone to read, print or keep goes in PDF."),
     [L("Pergunte: alguém ainda vai escrever nisso?", "Ask: will anyone still write in it?"), L("Pronto e para enviar: PDF.", "Finished and for sending: PDF.")]),
   lab(L("Exporte o pedido em PDF com um nome que se acha e assine com a conta gov.br", "Export the request as a PDF with a findable name and sign it with the gov.br account"),
     "documento",
     {"nome": "pedido ponte FINAL (2).docx",
      "blocos": [{"id": "t", "txt": L("Pedido de conserto da ponte do Rio Igará", "Request to repair the Igará River bridge"), "estilo": "titulo1"},
                 {"id": "p1", "txt": L("A associação de moradores pede o conserto da ponte de madeira da Rua do Porto, com troca das tábuas soltas e corrimão.", "The residents' association requests the repair of the wooden bridge on Rua do Porto, replacing the loose planks and adding handrails."), "estilo": "normal"},
                 {"id": "p2", "txt": L("Antônio Ferreira, presidente da associação. Igará, dezembro de 2026.", "Antônio Ferreira, association chair. Igará, December 2026."), "estilo": "normal"}]},
     [meta(L("Exportar em **PDF**", "Export as **PDF**"), ["exportou", "pdf"]),
      meta(L("Nome começando pela data, no padrão **2026-12-…**", "A name starting with the date, as **2026-12-…**"), ["exportou", "pdf", {"re": "^2026-12-[a-z0-9-]+\\.pdf$"}]),
      meta(L("**Assinar** o PDF com a conta gov.br", "**Sign** the PDF with the gov.br account"), ["assinado"])],
     [{"a": "exportar", "nome": "2026-12-pedido-ponte", "formato": "pdf"}, {"a": "assinar", "via": "govbr"}],
     L("O PDF `2026-12-pedido-ponte.pdf` abre igual no computador da prefeitura e fica em ordem de data com os outros pedidos. O DOCX continua guardado para mudar depois. A assinatura gov.br vai **no PDF**: por isso exportar vem antes de assinar.",
       "The PDF `2026-12-pedido-ponte.pdf` opens the same on the city hall's computer and sits in date order with the other requests. The DOCX stays saved for later changes. The gov.br signature goes **on the PDF**: that's why exporting comes before signing."),
     [L("Embaixo, em Exportar: troque o nome por algo como 2026-12-pedido-ponte e escolha PDF.", "Below, in Export: change the name to something like 2026-12-pedido-ponte and choose PDF."), L("Depois de exportar, use o botão de assinar com a conta gov.br.", "After exporting, use the sign-with-gov.br button.")],
     assinatura=True)],
  escolha(L("A escola mandou um PDF assinado pela conta gov.br da diretora. Como conferir se a assinatura vale?", "The school sent a PDF signed with the head teacher's gov.br account. How do you check the signature is valid?"),
     [(L("No validador oficial do governo, enviando o próprio PDF", "On the government's official validator, uploading the PDF itself"), True, L("Isso: o validador diz quem assinou e se o arquivo mudou depois.", "Right: the validator says who signed and whether the file changed afterwards.")),
      (L("Olhando se tem o brasão da escola e o nome da diretora no fim", "Checking it has the school's crest and the head's name at the end"), False, L("Brasão e nome se copiam; a assinatura digital é que prova.", "Crests and names get copied; the digital signature is the proof.")),
      (L("Imprimindo e comparando com a assinatura dela no papel", "Printing it and comparing with her signature on paper"), False, L("A assinatura eletrônica não é um desenho; ela se confere no validador.", "An electronic signature isn't a drawing; it's checked on the validator."))],
     L("Assinatura eletrônica se confere no validador oficial (validar.iti.gov.br): ele mostra quem assinou e avisa se o documento foi alterado.", "An electronic signature is checked on the official validator (validar.iti.gov.br): it shows who signed and warns if the document was altered."),
     [L("A assinatura eletrônica é um desenho ou um registro no arquivo?", "Is an electronic signature a drawing or a record in the file?"), L("Existe um site oficial para conferir.", "There's an official site to check.")]),
  L("Ainda vai mexer: **editável**. Pronto para enviar: **PDF**, exportado com nome que começa pela data. Assinatura gov.br vai no PDF e se confere no validador oficial.", "Still being changed: **editable**. Ready to send: **PDF**, exported with a name starting with the date. The gov.br signature goes on the PDF and is checked on the official validator."),
  [escolha(L("Para assinar um documento com a conta gov.br, qual nível de conta é preciso?", "To sign a document with the gov.br account, what account level is needed?"),
     [(L("Qualquer nível, inclusive o bronze recém-criado", "Any level, even a newly created bronze one"), False, L("Bronze não basta para assinar.", "Bronze isn't enough to sign.")),
      (L("Prata ou ouro", "Silver or gold"), True, L("Isso: são os níveis com identidade confirmada.", "Right: those are the levels with confirmed identity.")),
      (L("Só o ouro, com certificado digital comprado", "Only gold, with a purchased digital certificate"), False, L("Prata já assina, e o serviço é grátis.", "Silver already signs, and the service is free."))],
     L("A assinatura eletrônica gov.br pede conta **prata ou ouro** e é gratuita.", "The gov.br electronic signature needs a **silver or gold** account and is free."),
     [L("Bronze é o nível mais básico.", "Bronze is the most basic level."), L("São dois níveis acima dele.", "It's the two levels above it.")])],
  resumo=L("O pedido da ponte precisa ir para a prefeitura em PDF, assinado, sem papel.", "The bridge request has to go to the city hall as a signed PDF, without paper.")))

M.append(missao("m05c", 5, L("O formulário da matrícula", "The enrolment form"), "tonho",
  L("O telecentro abriu turma de informática para a terceira idade, e a inscrição é um formulário em PDF: preencher, salvar e devolver assinado. O Seu Tonho já ia imprimir, preencher à caneta, assinar, tirar foto e mandar. A Capybara sugeriu fazer tudo no próprio arquivo.",
    "The telecentre opened a computer class for older adults, and enrolment is a PDF form: fill it in, save it and send it back signed. Seu Tonho was about to print it, fill it in by pen, sign, take a photo and send it. Capybara suggested doing it all in the file itself."),
  L("Muitos PDFs de inscrição, matrícula e requerimento são **formulários preenchíveis**: têm campos onde se digita direto, no computador ou no celular.\n"
    "- Campo com **asterisco (*)** é obrigatório. Os outros dá para deixar em branco.\n"
    "- Preste atenção ao **formato pedido**: data como dd/mm/aaaa, CPF com 11 números, telefone com DDD.\n"
    "- **Releia antes de assinar**: depois da assinatura, qualquer mudança no arquivo aparece no validador como alteração.\n"
    "- Salve com um nome que diga o que é e só então assine e envie.\n"
    "Imprimir, preencher à caneta e fotografar funciona, mas a foto torta e escura é a causa mais comum de pedido devolvido.",
    "Many enrolment, registration and request PDFs are **fillable forms**: they have fields you type into directly, on a computer or phone.\n"
    "- A field with an **asterisk (*)** is required. The others can be left blank.\n"
    "- Watch the **requested format**: dates as dd/mm/yyyy, CPF with 11 digits, phone with area code.\n"
    "- **Reread before signing**: after the signature, any change to the file shows up on the validator as an alteration.\n"
    "- Save with a name that says what it is, and only then sign and send.\n"
    "Printing, filling by pen and photographing works, but a crooked, dark photo is the most common reason a request gets sent back."),
  [termo(L("Formulário preenchível", "Fillable form"), L("PDF com campos onde se digita direto, sem imprimir.", "A PDF with fields you type into directly, without printing.")),
   termo(L("Campo obrigatório", "Required field"), L("Campo marcado com asterisco (*): sem ele, o pedido não vale.", "A field marked with an asterisk (*): without it, the request isn't valid."))],
  [ordenar(L("Ponha em ordem o caminho do formulário da matrícula.", "Put the enrolment form's steps in order."),
     [L("Abrir o PDF e preencher os campos, começando pelos obrigatórios (*)", "Open the PDF and fill in the fields, starting with the required ones (*)"),
      L("Reler tudo: nome completo, CPF, data e telefone", "Reread everything: full name, CPF, date and phone"),
      L("Exportar em PDF com um nome que diga o que é", "Export as a PDF with a name that says what it is"),
      L("Assinar o PDF com a conta gov.br", "Sign the PDF with the gov.br account"),
      L("Enviar para o telecentro", "Send it to the telecentre")],
     L("Preencher, **reler**, salvar com nome claro, **assinar** e só então enviar. Reler vem antes da assinatura porque, depois dela, qualquer correção conta como alteração do documento.", "Fill in, **reread**, save with a clear name, **sign**, and only then send. Rereading comes before signing because, afterwards, any correction counts as altering the document."),
     [L("A assinatura é quase o último passo. Por quê?", "The signature is nearly the last step. Why?"), L("Releia antes de assinar, envie depois.", "Reread before signing, send after.")]),
   lab(L("Preencha a matrícula do Seu Tonho, salve em PDF e assine", "Fill in Seu Tonho's enrolment, save as PDF and sign"),
     "documento",
     {"nome": "matricula-informatica.pdf",
      "blocos": [{"id": "t", "txt": L("Telecentro de Igará: matrícula na turma de informática", "Igará Telecentre: computer class enrolment"), "estilo": "titulo1"},
                 {"id": "p", "txt": L("Dados do Seu Tonho: Antônio Ferreira, CPF 317.482.096-15, nascido em 14/03/1958, celular (75) 99812-3344.", "Seu Tonho's details: Antônio Ferreira, CPF 317.482.096-15, born 14/03/1958, mobile (75) 99812-3344."), "estilo": "normal"}],
      "campos": [
        {"id": "nome", "rot": L("Nome completo", "Full name"), "obrig": True, "v": ""},
        {"id": "cpf", "rot": "CPF", "obrig": True, "v": "", "ajuda": L("11 números, com ou sem pontos", "11 digits, with or without dots")},
        {"id": "nasc", "rot": L("Data de nascimento", "Date of birth"), "obrig": True, "v": "", "ajuda": L("dd/mm/aaaa", "dd/mm/yyyy")},
        {"id": "tel", "rot": L("Celular com DDD", "Mobile with area code"), "obrig": True, "v": ""},
        {"id": "obs", "rot": L("Observações (opcional)", "Notes (optional)"), "v": ""}]},
     [meta(L("Nome completo do Seu Tonho", "Seu Tonho's full name"), ["campo", "nome", {"re": "^ant[oô]nio\\s+ferreira$"}]),
      meta(L("CPF com 11 números", "CPF with 11 digits"), ["campo", "cpf", {"re": "^\\d{3}\\.?\\d{3}\\.?\\d{3}-?\\d{2}$"}]),
      meta(L("Nascimento no formato dd/mm/aaaa", "Date of birth as dd/mm/yyyy"), ["campo", "nasc", {"re": "^14/03/1958$"}]),
      meta(L("Celular com DDD", "Mobile with area code"), ["campo", "tel", {"re": "^\\(?75\\)?\\s?9?\\d{4}-?\\d{4}$"}]),
      meta(L("Exportar em PDF e **assinar** com a conta gov.br", "Export as PDF and **sign** with the gov.br account"), ["assinado"])],
     [{"a": "campo", "id": "nome", "v": "Antônio Ferreira"}, {"a": "campo", "id": "cpf", "v": "317.482.096-15"}, {"a": "campo", "id": "nasc", "v": "14/03/1958"},
      {"a": "campo", "id": "tel", "v": "(75) 99812-3344"}, {"a": "exportar", "nome": "2026-12-matricula-antonio-ferreira", "formato": "pdf"}, {"a": "assinar", "via": "govbr"}],
     L("Os quatro campos com asterisco foram preenchidos no formato pedido; observações podem ficar em branco. Com tudo relido, o PDF foi salvo com nome claro e assinado. Sem impressora, sem caneta e sem foto torta.",
       "The four asterisked fields were filled in the requested format; notes can stay blank. With everything reread, the PDF was saved with a clear name and signed. No printer, no pen and no crooked photo."),
     [L("Os dados estão no parágrafo de cima: copie para cada campo.", "The details are in the paragraph above: copy them into each field."), L("Data como 14/03/1958. Depois exporte em PDF e assine.", "Date as 14/03/1958. Then export as PDF and sign.")],
     assinatura=True)],
  multipla(L("Caso novo: um requerimento online da escola tem estes campos. Quais o Seu Tonho deve conferir antes de assinar?", "New case: a school request online has these fields. Which should Seu Tonho check before signing?"),
     [(L("Se o nome da neta está completo e sem erro de digitação", "Whether his granddaughter's name is complete with no typos"), True),
      (L("Se a data está no formato pedido (dd/mm/aaaa)", "Whether the date is in the requested format (dd/mm/yyyy)"), True),
      (L("Se todos os campos com asterisco estão preenchidos", "Whether every asterisked field is filled in"), True),
      (L("Se a cor da letra combina com o brasão da escola", "Whether the font colour matches the school crest"), False),
      (L("Se escreveu algo nos campos opcionais, mesmo sem ter o que dizer", "Whether he wrote something in the optional fields, even with nothing to say"), False)],
     L("Antes de assinar, confira os dados, o formato e os campos obrigatórios. Cor da letra não importa, e campo opcional pode ficar vazio.", "Before signing, check the details, the format and the required fields. Font colour doesn't matter, and optional fields can stay empty."),
     [L("O que faria o pedido voltar?", "What would get the request sent back?"), L("Erro de dado, formato errado ou campo obrigatório vazio.", "Wrong details, wrong format or an empty required field.")]),
  L("Formulário em PDF se preenche **no arquivo**: obrigatórios (*) no formato pedido, **reler**, salvar com nome claro, **assinar** e enviar.", "A PDF form is filled **in the file**: required fields (*) in the requested format, **reread**, save with a clear name, **sign** and send."),
  [escolha(L("Num formulário, o que quer dizer o asterisco (*) ao lado do campo?", "On a form, what does the asterisk (*) next to a field mean?"),
     [(L("Que o campo é opcional e pode ficar vazio", "That the field is optional and can stay empty"), False, L("É o contrário.", "It's the opposite.")),
      (L("Que aquele campo é obrigatório", "That the field is required"), True, L("Isso: sem ele o pedido não vale.", "Right: without it the request isn't valid.")),
      (L("Que o campo só aceita letras maiúsculas e números", "That the field only accepts capital letters and numbers"), False, L("O formato vem na ajuda do campo, não no asterisco.", "The format comes in the field's hint, not the asterisk."))],
     L("Asterisco marca campo **obrigatório**.", "An asterisk marks a **required** field."),
     [L("O que acontece se ficar vazio?", "What happens if it's left empty?"), L("O pedido volta.", "The request comes back.")])],
  resumo=L("A matrícula da turma de informática vai inteira pelo arquivo: preenchida, assinada e sem papel.", "The computer class enrolment goes entirely through the file: filled in, signed and paperless.")))

# ======================= Mundo 6 · Sheets =======================
def contas_do_mes():
    return {"cols": 3, "linhas": 8, "celulas": {
        "A1": "Conta", "B1": "Valor (R$)",
        "A2": "Luz", "B2": "132,40", "A3": "Água", "B3": "58,90", "A4": "Gás", "B4": "115,00", "A5": "Internet", "B5": "99,90",
        "A6": "Total"}}

M.append(missao("m06a", 6, L("Células, linhas e colunas", "Cells, rows and columns"), "capybara",
  L("O Seu Tonho anota as contas do mês num caderno e soma na calculadora, e todo mês a soma dá diferente. A Capybara abriu uma planilha no computador do telecentro: “a gente escreve uma vez como se faz a conta, e ela refaz sozinha sempre que um número mudar”.",
    "Seu Tonho writes the month's bills in a notebook and adds them on a calculator, and every month the total comes out different. Capybara opened a spreadsheet on the telecentre computer: “we write how to do the sum once, and it redoes it by itself whenever a number changes”."),
  L("Uma planilha é uma grade. As **colunas** têm letras (A, B, C), as **linhas** têm números (1, 2, 3), e cada quadradinho é uma **célula**, com um endereço: **B3** é a coluna B, linha 3.\n"
    "- Numa célula vai um **valor** (um texto como “Luz” ou um número como 132,40) ou uma **fórmula**.\n"
    "- Fórmula sempre começa com **=**. `=B2+B3` soma o que está em B2 e B3. Se B2 mudar, o resultado muda sozinho.\n"
    "- **Intervalo** é um pedaço da grade: `B2:B5` quer dizer “de B2 até B5”.\n"
    "- `=SOMA(B2:B5)` soma o intervalo inteiro. (Em inglês, a função se chama SUM; no Brasil, as planilhas usam SOMA e separam com ponto e vírgula.)\n"
    "A regra de ouro: na fórmula, use o **endereço** da célula, não o número digitado. `=132,40+58,90` dá a conta certa hoje e errada no mês que vem.",
    "A spreadsheet is a grid. **Columns** have letters (A, B, C), **rows** have numbers (1, 2, 3), and each little square is a **cell**, with an address: **B3** is column B, row 3.\n"
    "- A cell holds a **value** (text like “Electricity” or a number like 132.40) or a **formula**.\n"
    "- A formula always starts with **=**. `=B2+B3` adds what's in B2 and B3. If B2 changes, the result changes by itself.\n"
    "- A **range** is a piece of the grid: `B2:B5` means “from B2 to B5”.\n"
    "- `=SOMA(B2:B5)` adds the whole range. (In English spreadsheets the function is SUM; Brazilian ones use SOMA and separate with semicolons.)\n"
    "The golden rule: in a formula, use the cell's **address**, not the typed number. `=132.40+58.90` is right today and wrong next month."),
  [termo(L("Célula", "Cell"), L("Cada quadradinho da planilha, com endereço de coluna e linha, como B3.", "Each little square of the spreadsheet, with a column-and-row address, like B3.")),
   termo(L("Fórmula", "Formula"), L("Conta escrita na célula, começando com =, que se refaz quando os números mudam.", "A sum written in a cell, starting with =, that redoes itself when the numbers change.")),
   termo(L("Intervalo", "Range"), L("Um pedaço da grade, como B2:B5 (de B2 até B5).", "A piece of the grid, like B2:B5 (from B2 to B5)."))],
  [classificar(L("O que está em cada célula?", "What's in each cell?"),
     [("valor", L("Valor (escrito à mão)", "Value (typed by hand)")), ("formula", L("Fórmula (conta que se refaz)", "Formula (a sum that redoes itself)"))],
     [("Luz", "valor"), ("132,40", "valor"), ("=SOMA(B2:B5)", "formula"), ("=B2*12", "formula"), ("Total", "valor")],
     L("Tudo o que começa com **=** é fórmula; o resto é valor. “132,40” é um número, mas foi digitado: não muda sozinho.", "Anything starting with **=** is a formula; the rest are values. “132.40” is a number, but it was typed: it doesn't change by itself."),
     [L("Olhe o primeiro caractere.", "Look at the first character."), L("Começou com =, é fórmula.", "Starts with =, it's a formula.")]),
   lab(L("Some as contas do mês com uma fórmula", "Add up the month's bills with a formula"),
     "planilha", contas_do_mes(),
     [meta(L("Em **B6**, uma fórmula com **SOMA** e o intervalo das contas (sem digitar os números)", "In **B6**, a formula with **SOMA** and the bills' range (without typing the numbers)"), ["formula", "B6", {"usa": ["SOMA"], "semNumero": True}]),
      meta(L("A conta de luz chegou corrigida: troque **B2** para **142,40** e veja o total mudar sozinho", "The electricity bill came corrected: change **B2** to **142.40** and watch the total change by itself"), ["valor", "B6", 416.2])],
     [{"a": "editar", "ref": "B6", "v": "=SOMA(B2:B5)"}, {"a": "editar", "ref": "B2", "v": "142,40"}],
     L("`=SOMA(B2:B5)` soma da luz à internet. Quando a luz mudou para 142,40, o total foi de 406,20 para 416,20 sem ninguém refazer a conta: é por isso que a fórmula usa endereços, não números.",
       "`=SOMA(B2:B5)` adds from electricity to internet. When electricity changed to 142.40, the total went from 406.20 to 416.20 without anyone redoing the sum: that's why the formula uses addresses, not numbers."),
     [L("Clique em B6, escreva na barra de cima =SOMA(B2:B5) e aperte Enter.", "Click B6, type =SOMA(B2:B5) in the bar above and press Enter."), L("Depois clique em B2, troque para 142,40 e aperte Enter.", "Then click B2, change it to 142,40 and press Enter.")])],
  numero(L("Caso novo: A2 tem 30, A3 tem 45 e A4 tem 25. Quanto mostra a célula com =SOMA(A2:A4)?", "New case: A2 has 30, A3 has 45 and A4 has 25. What does the cell with =SOMA(A2:A4) show?"), 100,
     L("A2:A4 é A2, A3 e A4: 30 + 45 + 25 = 100.", "A2:A4 is A2, A3 and A4: 30 + 45 + 25 = 100."),
     [L("O intervalo A2:A4 tem três células.", "The range A2:A4 has three cells."), L("Some as três.", "Add the three.")], tolerancia=0),
  L("Endereço é **coluna + linha** (B3). Fórmula começa com **=** e usa **endereços**, não números digitados: aí ela se refaz sozinha.", "An address is **column + row** (B3). A formula starts with **=** and uses **addresses**, not typed numbers: then it redoes itself."),
  [escolha(L("Por que `=SOMA(B2:B5)` é melhor que `=132,40+58,90+115+99,90`?", "Why is `=SOMA(B2:B5)` better than `=132.40+58.90+115+99.90`?"),
     [(L("Porque ela acompanha quando um valor da lista muda", "Because it follows along when a value in the list changes"), True, L("Isso: a com números digitados fica presa ao mês de hoje.", "Right: the one with typed numbers is stuck on this month.")),
      (L("Porque a planilha não sabe somar números com vírgula", "Because the spreadsheet can't add numbers with commas"), False, L("Ela soma; o problema é que os números não mudam sozinhos.", "It can add them; the problem is the numbers don't change by themselves.")),
      (L("Porque é mais curta e a planilha cobra por letra digitada", "Because it's shorter and the spreadsheet charges per letter"), False, L("Ninguém cobra por letra; a vantagem é acompanhar as mudanças.", "Nobody charges per letter; the advantage is following changes."))],
     L("Fórmula com **endereços** se refaz quando os valores mudam.", "A formula with **addresses** redoes itself when the values change."),
     [L("O que acontece no mês que vem?", "What happens next month?"), L("Os valores mudam; os endereços, não.", "The values change; the addresses don't.")])],
  resumo=L("As contas do mês do Seu Tonho, somadas uma vez e para sempre.", "Seu Tonho's monthly bills, added once and for all.")))

M.append(missao("m06b", 6, L("Copiar a fórmula para baixo", "Copying the formula down"), "jaci",
  L("A Dona Cida vende pastel, caldo de cana e bolo na feira de Igará e pediu ajuda para fazer a conta do dia: preço vezes quantidade de cada produto, e depois os 10% que ela paga à associação pela barraca. A Jaci montou a planilha; falta ensinar a planilha a fazer a conta de cada linha sem digitar quatro fórmulas.",
    "Dona Cida sells pastries, sugarcane juice and cake at the Igará market and asked for help with the day's maths: price times quantity for each product, then the 10% she pays the association for the stall. Jaci set up the spreadsheet; what's left is teaching it to do each row's sum without typing four formulas."),
  L("Quando várias linhas fazem a mesma conta, escreva a fórmula **uma vez** e **copie para baixo** (o “preencher para baixo”, ou arrastar a alcinha do canto da célula).\n"
    "- A planilha **ajusta os endereços** ao copiar: `=B2*C2` na linha 2 vira `=B3*C3` na linha 3. Isso se chama **referência relativa**: “a célula duas colunas à esquerda, na minha linha”.\n"
    "- Às vezes um endereço **não pode andar**, como a taxa que fica numa célula só. Aí se usa o **cifrão**: `$B$8` quer dizer “sempre B8”. É a **referência absoluta**.\n"
    "- Porcentagem: 10% é o mesmo que 0,1. `=D2*10%` dá dez por cento de D2.\n"
    "- `=MÉDIA(D2:D5)` dá a média do intervalo; `=MÁXIMO` e `=MÍNIMO`, o maior e o menor.",
    "When several rows do the same sum, write the formula **once** and **copy it down** (“fill down”, or drag the cell's corner handle).\n"
    "- The spreadsheet **adjusts the addresses** as it copies: `=B2*C2` in row 2 becomes `=B3*C3` in row 3. That's called a **relative reference**: “the cell two columns to my left, on my row”.\n"
    "- Sometimes an address **must not move**, like a rate kept in one single cell. Then you use the **dollar sign**: `$B$8` means “always B8”. That's an **absolute reference**.\n"
    "- Percentages: 10% is the same as 0.1. `=D2*10%` gives ten per cent of D2.\n"
    "- `=MÉDIA(D2:D5)` gives the range's average; `=MÁXIMO` and `=MÍNIMO`, the largest and smallest."),
  [termo(L("Referência relativa", "Relative reference"), L("Endereço que muda ao copiar a fórmula, acompanhando a linha (B2 vira B3).", "An address that changes as the formula is copied, following the row (B2 becomes B3).")),
   termo(L("Referência absoluta", "Absolute reference"), L("Endereço com cifrão, como $B$8, que não muda ao copiar.", "An address with dollar signs, like $B$8, that doesn't change when copied.")),
   termo(L("Preencher para baixo", "Fill down"), L("Copiar a fórmula de uma célula para as de baixo, ajustando os endereços.", "Copy a cell's formula to the ones below, adjusting the addresses."))],
  [escolha(L("D2 tem `=B2*C2`. Você copia para D3. O que aparece em D3?", "D2 has `=B2*C2`. You copy it to D3. What appears in D3?"),
     [(L("=B2*C2, igualzinho, porque copiar não muda nada", "=B2*C2, exactly the same, because copying changes nothing"), False, L("A planilha ajusta os endereços relativos.", "The spreadsheet adjusts relative addresses.")),
      (L("=B3*C3", "=B3*C3"), True, L("Isso: a fórmula desceu uma linha, e os endereços também.", "Right: the formula moved down a row, and so did the addresses.")),
      (L("=B2*C3, porque só a última letra da fórmula muda de linha", "=B2*C3, because only the formula's last letter changes row"), False, L("Todos os endereços sem cifrão andam juntos.", "Every address without dollar signs moves together."))],
     L("Copiar uma linha para baixo soma 1 a todas as linhas dos endereços relativos: `=B2*C2` vira `=B3*C3`.", "Copying one row down adds 1 to every row in the relative addresses: `=B2*C2` becomes `=B3*C3`."),
     [L("Pense: “o preço da minha linha vezes a quantidade da minha linha”.", "Think: “my row's price times my row's quantity”."), L("Na linha 3, a fórmula olha a linha 3.", "On row 3, the formula looks at row 3.")]),
   lab(L("Calcule o total de cada produto e os 10% da associação, escrevendo cada fórmula uma vez só", "Work out each product's total and the association's 10%, writing each formula only once"),
     "planilha",
     {"cols": 5, "linhas": 8, "celulas": {
        "A1": "Produto", "B1": "Preço", "C1": "Qtd", "D1": "Total", "E1": "Associação",
        "A2": "Pastel", "B2": "8,00", "C2": "42", "A3": "Caldo de cana", "B3": "6,50", "C3": "35",
        "A4": "Bolo (fatia)", "B4": "5,00", "C4": "18", "A5": "Pamonha", "B5": "7,00", "C5": "14",
        "A8": "Taxa da barraca (10%)", "B8": "0,1"}},
     [meta(L("Em **D2**, `=B2*C2`, copiada para baixo até **D5**", "In **D2**, `=B2*C2`, copied down to **D5**"), ["formula", ["D2", "D3", "D4", "D5"], {"semNumero": True}]),
      meta(L("Totais certos (pastel R$ 336,00 … pamonha R$ 98,00)", "Right totals (pastry R$ 336.00 … pamonha R$ 98.00)"), ["valor", "D5", 98]),
      meta(L("Em **E2:E5**, a parte da associação usando a taxa de **B8** com cifrão (**$B$8**)", "In **E2:E5**, the association's share using the rate in **B8** with dollar signs (**$B$8**)"), ["formula", ["E2", "E3", "E4", "E5"], {"absoluta": True}]),
      meta(L("A associação recebe R$ 33,60 do pastel", "The association gets R$ 33.60 from the pastries"), ["valor", "E2", 33.6])],
     [{"a": "editar", "ref": "D2", "v": "=B2*C2"}, {"a": "preencher", "de": "D2", "ate": "D5"},
      {"a": "editar", "ref": "E2", "v": "=D2*$B$8"}, {"a": "preencher", "de": "E2", "ate": "E5"}],
     L("`=B2*C2` desce como `=B3*C3`, `=B4*C4`, `=B5*C5`: cada linha olha o próprio preço e a própria quantidade. Na associação, `=D2*$B$8`: o D anda com a linha, mas o $B$8 fica preso na taxa. Sem o cifrão, a fórmula da linha 3 olharia B9, que está vazia, e daria zero.",
       "`=B2*C2` goes down as `=B3*C3`, `=B4*C4`, `=B5*C5`: each row looks at its own price and quantity. For the association, `=D2*$B$8`: D moves with the row, but $B$8 stays locked on the rate. Without the dollar signs, row 3's formula would look at B9, which is empty, and give zero."),
     [L("Escreva =B2*C2 em D2, depois use “Preencher para baixo” até D5.", "Type =B2*C2 in D2, then use “Fill down” to D5."), L("Em E2, =D2*$B$8 e preencha até E5. O cifrão segura a taxa no lugar.", "In E2, =D2*$B$8 and fill down to E5. The dollar signs hold the rate in place.")],
     preencher=True)],
  escolha(L("Caso novo: E2 tem `=D2*B8` (sem cifrão). Copiada para E3, que fórmula aparece, e por que dá zero?", "New case: E2 has `=D2*B8` (no dollar signs). Copied to E3, what formula appears, and why is it zero?"),
     [(L("=D3*B8, e dá zero porque D3 ainda não tem valor", "=D3*B8, and it's zero because D3 has no value yet"), False, L("O B8 também andaria: sem cifrão, nada fica preso.", "B8 would move too: without dollar signs, nothing stays locked.")),
      (L("=D3*B9, e B9 está vazia", "=D3*B9, and B9 is empty"), True, L("Isso: o endereço da taxa desceu junto.", "Right: the rate's address moved down too.")),
      (L("=D2*B8, porque a planilha não muda fórmula com porcentagem", "=D2*B8, because the spreadsheet doesn't change formulas with percentages"), False, L("A porcentagem não impede o ajuste dos endereços.", "Percentages don't stop addresses being adjusted."))],
     L("Sem cifrão, todo endereço anda ao copiar. Para a taxa ficar parada, escreva `$B$8`.", "Without dollar signs, every address moves when copied. For the rate to stay put, write `$B$8`."),
     [L("Copiar uma linha para baixo soma 1 em todas as linhas sem cifrão.", "Copying one row down adds 1 to every row without a dollar sign."), L("Onde estava a taxa? Para onde o endereço foi?", "Where was the rate? Where did the address go?")]),
  L("Escreva a fórmula **uma vez** e **copie para baixo**: os endereços relativos acompanham a linha. O que não pode andar leva **cifrão** ($B$8).", "Write the formula **once** and **copy it down**: relative addresses follow the row. Whatever mustn't move gets **dollar signs** ($B$8)."),
  [escolha(L("O que o cifrão faz em `$B$8`?", "What do the dollar signs do in `$B$8`?"),
     [(L("Formata a célula como dinheiro, em reais", "Formats the cell as money, in reais"), False, L("Aqui o cifrão não tem nada a ver com moeda.", "Here the dollar sign has nothing to do with currency.")),
      (L("Prende o endereço: copiando a fórmula, continua B8", "Locks the address: copying the formula, it stays B8"), True, L("Isso: é a referência absoluta.", "Right: it's an absolute reference.")),
      (L("Esconde a célula B8 de quem abrir a planilha", "Hides cell B8 from whoever opens the spreadsheet"), False, L("Nada fica escondido; o endereço só fica fixo.", "Nothing is hidden; the address just stays fixed."))],
     L("O cifrão fixa a coluna e a linha do endereço ao copiar a fórmula.", "The dollar signs fix the address's column and row when the formula is copied."),
     [L("Pense em copiar para baixo.", "Think about copying down."), L("Preso, não muda.", "Locked, it doesn't change.")])],
  resumo=L("A conta da barraca da Dona Cida, uma fórmula por coluna e a taxa presa no lugar.", "Dona Cida's stall maths, one formula per column and the rate locked in place.")))

M.append(missao("m06c", 6, L("O caixa da venda", "The stall's till"), "jaci",
  L("A Dona Cida voltou: a planilha de vendas da semana mostra um total que não bate com o dinheiro da caixinha, a média por dia aparece como `#DIV/0!` e ela quer um gráfico para mostrar na reunião da associação. A Jaci deixou o desafio inteiro com você, e só vai perguntar no fim: como você sabe que agora está certo?",
    "Dona Cida is back: the week's sales spreadsheet shows a total that doesn't match the cash box, the daily average shows `#DIV/0!` and she wants a chart to show at the association meeting. Jaci left the whole challenge to you and will only ask at the end: how do you know it's right now?"),
  L("Erros de planilha têm cara conhecida:\n"
    "- **Número guardado como texto:** fica encostado à esquerda (número de verdade encosta à direita) e às vezes tem um triângulo verde no canto. Acontece com dado copiado de outro lugar ou digitado com apóstrofo. A SOMA **pula** esse número, e o total fica menor, sem aviso. Corrige-se redigitando o número ou convertendo.\n"
    "- **#DIV/0!:** a fórmula dividiu por zero ou por uma célula vazia. Preencha o divisor.\n"
    "- **#NOME?:** nome de função escrito errado (SOMA com dois M, por exemplo). **#VALOR!:** conta com texto no meio.\n"
    "- **Ordenar** a tabela por uma coluna (do maior para o menor) mostra o que mais vende. Ordene a tabela **inteira**, não só uma coluna, para cada produto continuar com o seu valor.\n"
    "- **Gráfico:** colunas para **comparar** categorias; linha para **mudança no tempo**; pizza para **partes de um todo**, com poucas fatias.\n"
    "Para saber que está certo, confira com uma **conta de controle**: some na mão um pedaço, ou compare com o dinheiro da caixinha.",
    "Spreadsheet errors have familiar faces:\n"
    "- **Number stored as text:** it sits on the left (real numbers sit on the right) and sometimes has a green triangle in the corner. It happens with data copied from elsewhere or typed with an apostrophe. SOMA **skips** it, and the total comes out smaller, with no warning. Fix it by retyping the number or converting.\n"
    "- **#DIV/0!:** the formula divided by zero or by an empty cell. Fill in the divisor.\n"
    "- **#NOME?:** a function name spelled wrong (SOMMA, for instance). **#VALOR!:** a sum with text in the middle.\n"
    "- **Sorting** the table by one column (largest to smallest) shows what sells most. Sort the **whole** table, not just one column, so each product keeps its value.\n"
    "- **Chart:** columns to **compare** categories; a line for **change over time**; pie for **parts of a whole**, with few slices.\n"
    "To know it's right, check with a **control sum**: add a piece by hand, or compare with the cash box."),
  [termo(L("Número como texto", "Number stored as text"), L("Número que a planilha tratou como palavra: a SOMA não conta.", "A number the spreadsheet treated as a word: SOMA doesn't count it.")),
   termo(L("#DIV/0!", "#DIV/0!"), L("Erro de divisão por zero ou por célula vazia.", "Error from dividing by zero or by an empty cell.")),
   termo(L("Ordenar", "Sort"), L("Reorganizar as linhas da tabela pela ordem de uma coluna.", "Rearrange the table's rows by one column's order."))],
  [classificar(L("Qual é a causa provável de cada problema?", "What's the likely cause of each problem?"),
     [("texto", L("Número guardado como texto", "Number stored as text")), ("div", L("Divisão por célula vazia", "Division by an empty cell")), ("nome", L("Função escrita errado", "Function spelled wrong"))],
     [(L("O total ficou menor que a soma feita na calculadora", "The total came out smaller than the calculator sum"), "texto"),
      (L("A média aparece como #DIV/0!", "The average shows #DIV/0!"), "div"),
      (L("A célula mostra #NOME? depois de escrever =SOMMA(B2:B5)", "The cell shows #NOME? after typing =SOMMA(B2:B5)"), "nome"),
      (L("Um valor está encostado à esquerda, com triângulo verde", "A value sits on the left, with a green triangle"), "texto")],
     L("Total menor e número à esquerda: **texto** fingindo de número. #DIV/0!: o divisor está vazio. #NOME?: a planilha não conhece a função escrita.", "A smaller total and a number on the left: **text** pretending to be a number. #DIV/0!: the divisor is empty. #NOME?: the spreadsheet doesn't know the function as written."),
     [L("A SOMA pula o que não é número.", "SOMA skips what isn't a number."), L("Cada erro com # tem um nome que dá a pista.", "Each # error has a name that gives the clue.")]),
   lab(L("Conserte a planilha da semana, ordene pelo que mais vendeu e escolha o gráfico", "Fix the week's spreadsheet, sort by best seller and choose the chart"),
     "planilha",
     {"cols": 2, "linhas": 9, "celulas": {
        "A1": "Produto", "B1": "Vendido (R$)",
        "A2": "Pastel", "B2": "'84,00", "A3": "Caldo de cana", "B3": "126,50", "A4": "Bolo", "B4": "'45,00", "A5": "Pamonha", "B5": "98,00",
        "A6": "Total", "B6": "=SOMA(B2:B5)", "A7": "Dias de feira", "A8": "Média por dia", "B8": "=B6/B7",
        "A9": "Caixinha: R$ 353,50"}},
     [meta(L("Pastel e bolo viram **número de verdade** (o total passa a bater com a caixinha: R$ 353,50)", "Pastry and cake become **real numbers** (the total now matches the cash box: R$ 353.50)"), ["valor", "B6", 353.5]),
      meta(L("Sem **#DIV/0!**: a feira teve **3** dias", "No **#DIV/0!**: the market ran for **3** days"), ["valor", "B8", 117.83, 0.01]),
      meta(L("A tabela **ordenada** pelo valor vendido, do maior para o menor", "The table **sorted** by amount sold, largest to smallest"), ["ordenada", "B", 2, 5, "desc"]),
      meta(L("O gráfico que **compara** os produtos", "The chart that **compares** the products"), ["grafico", "coluna"])],
     [{"a": "editar", "ref": "B2", "v": "84,00"}, {"a": "editar", "ref": "B4", "v": "45,00"}, {"a": "editar", "ref": "B7", "v": "3"},
      {"a": "ordenar", "de": "A2", "ate": "B5", "col": "B", "dir": "desc"}, {"a": "grafico", "tipo": "coluna"}],
     L("Pastel e bolo estavam como texto: a SOMA dava 224,50 e escondia R$ 129,00. Redigitados, o total bate com a caixinha, e essa é a conta de controle. A média pedia o número de dias em B7. Ordenando a tabela inteira (A e B juntas), o caldo de cana aparece no topo. Colunas comparam produtos; pizza com valores tão próximos confundiria, e linha é para tempo.",
       "Pastry and cake were text: SOMA gave 224.50 and hid R$ 129.00. Retyped, the total matches the cash box, and that's the control check. The average needed the number of days in B7. Sorting the whole table (A and B together), sugarcane juice comes out on top. Columns compare products; a pie with such close values would confuse, and a line is for time."),
     [L("Os valores encostados à esquerda são texto: clique e redigite o número. B7 precisa dos dias.", "The values on the left are text: click and retype the number. B7 needs the days."), L("Depois ordene pela coluna do valor, do maior para o menor, e escolha o gráfico de colunas.", "Then sort by the amount column, largest to smallest, and choose the column chart.")],
     ordenar={"de": "A2", "ate": "B5", "cols": [{"v": "B", "rot": L("Vendido (R$)", "Sold (R$)")}, {"v": "A", "rot": L("Produto", "Product")}]}, grafico=True)],
  escolha(L("Caso novo: a Jaci anotou quantos livros a biblioteca emprestou em cada mês do ano. Que gráfico mostra se os empréstimos estão subindo?", "New case: Jaci recorded how many books the library lent each month of the year. Which chart shows whether loans are rising?"),
     [(L("Pizza, com uma fatia para cada um dos doze meses", "Pie, with a slice for each of the twelve months"), False, L("Doze fatias parecidas não mostram subida nenhuma.", "Twelve similar slices show no rise at all.")),
      (L("Colunas lado a lado, uma para cada mês, em cores diferentes", "Side-by-side columns, one per month, in different colours"), False, L("Até dá, mas a linha mostra a tendência no tempo com mais clareza.", "It could work, but a line shows the trend over time more clearly.")),
      (L("Linha, com os meses em ordem", "Line, with the months in order"), True, L("Isso: mudança ao longo do tempo pede linha.", "Right: change over time calls for a line."))],
     L("**Linha** para o tempo, **colunas** para comparar categorias, **pizza** para partes de um todo com poucas fatias.", "**Line** for time, **columns** to compare categories, **pie** for parts of a whole with few slices."),
     [L("A pergunta é sobre comparar coisas ou sobre o tempo passando?", "Is the question about comparing things or about time passing?"), L("Subir e descer ao longo dos meses.", "Going up and down over the months.")]),
  L("Total que não bate: procure **número como texto**. `#DIV/0!`: preencha o divisor. Ordene a **tabela inteira**. Confira com uma **conta de controle**.", "A total that doesn't match: look for **numbers stored as text**. `#DIV/0!`: fill in the divisor. Sort the **whole table**. Check with a **control sum**."),
  [escolha(L("Você ordenou só a coluna de valores, sem a de produtos. O que acontece?", "You sorted only the values column, without the products one. What happens?"),
     [(L("Nada de mais: a planilha acompanha os produtos sozinha", "Nothing much: the spreadsheet follows the products by itself"), False, L("Se a coluna de produtos ficou de fora, ela não acompanha.", "If the products column was left out, it doesn't follow.")),
      (L("Os valores trocam de lugar e ficam com o produto errado", "The values swap places and end up with the wrong product"), True, L("Isso: por isso se ordena a tabela inteira.", "Right: that's why you sort the whole table.")),
      (L("A planilha mostra #VALOR! até a coluna voltar ao normal", "The spreadsheet shows #VALOR! until the column goes back to normal"), False, L("Não aparece erro nenhum: o estrago é silencioso.", "No error appears: the damage is silent."))],
     L("Ordenar uma coluna sozinha descasa as linhas. Selecione a tabela inteira antes de ordenar.", "Sorting one column alone mismatches the rows. Select the whole table before sorting."),
     [L("Cada linha é um produto com o seu valor.", "Each row is a product with its value."), L("Se só um lado mexe, o par se desfaz.", "If only one side moves, the pair breaks.")])],
  resumo=L("A planilha da Dona Cida mostra um total que não bate com a caixinha.", "Dona Cida's spreadsheet shows a total that doesn't match the cash box."), desafio=True))
