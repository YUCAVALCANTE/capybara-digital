"""Ato 4 · Entregar: mundos 10 (Safe), 11 (Verify) e 12 (AI)."""
from conteudo import *

M = []

# ======================= Mundo 10 · Safe =======================
M.append(missao("m10a", 10, L("O benefício bloqueado", "The blocked benefit"), "jaci",
  L("Dez da manhã, e o celular do Seu Tonho apita: “PREFEITURA DE IGARÁ INFORMA: seu benefício será BLOQUEADO hoje”. Ele já estava com o dedo no link quando a Jaci segurou a mão dele com a ponta da língua. “Calma. Quem tem pressa é o golpista. Vamos olhar essa mensagem com a lupa.”",
    "Ten in the morning, and Seu Tonho's phone beeps: “IGARÁ CITY HALL INFORMS: your benefit will be BLOCKED today”. His finger was already on the link when Jaci held his hand back with the tip of her tongue. “Easy. The one in a hurry is the scammer. Let's look at this message with the magnifier.”"),
  L("Golpe digital quase nunca quebra o celular: ele **convence a pessoa** a fazer alguma coisa. Por isso tem receita, e a receita se repete:\n"
    "- **Pressa**: “hoje”, “em 2 horas”, “última chance”. Pressa é para você não pensar.\n"
    "- **Medo ou prêmio**: bloqueio, multa, processo, dívida, ou um dinheiro que caiu do céu.\n"
    "- **Link ou número estranho**: endereço que não termina no domínio oficial, número que não está salvo.\n"
    "- **Pedido de dados ou de dinheiro**: senha, código que chegou por SMS, foto do documento, Pix, “taxa”.\n"
    "Às vezes o golpista **liga** fingindo ser do banco (a **falsa central** ou o **falso gerente**): sabe seu nome, seu CPF, os últimos números do cartão, porque esses dados vazam muito. Saber seus dados não prova nada. A regra que protege: **não use o caminho que a mensagem oferece**. Desligue, não toque no link e procure você mesmo o **canal oficial**: o número atrás do cartão, o aplicativo do banco já instalado, o site digitado à mão, o telefone 156 da prefeitura. Banco e governo **nunca** pedem senha, código ou transferência para uma “conta segura”.",
    "Digital scams almost never break the phone: they **convince the person** to do something. That's why they follow a recipe, and the recipe repeats:\n"
    "- **Hurry**: “today”, “within 2 hours”, “last chance”. Hurry is there so you won't think.\n"
    "- **Fear or a prize**: a block, a fine, a lawsuit, a debt, or money out of nowhere.\n"
    "- **Odd link or number**: an address that doesn't end in the official domain, a number that isn't saved.\n"
    "- **A request for data or money**: password, the code that came by SMS, a photo of your ID, a Pix, a “fee”.\n"
    "Sometimes the scammer **calls** pretending to be the bank (the **fake call centre** or **fake manager**): they know your name, your CPF, the last digits of your card, because that data leaks a lot. Knowing your data proves nothing. The rule that protects you: **don't use the route the message offers**. Hang up, don't tap the link, and find the **official channel** yourself: the number on the back of the card, the bank app you already have, the site typed by hand, the city hall's 156 number. Banks and government **never** ask for a password, a code or a transfer to a “safe account”."),
  [termo(L("Canal oficial", "Official channel"), L("Um caminho que você mesmo encontra: o app já instalado, o número atrás do cartão, o site digitado à mão.", "A route you find yourself: the app you already have, the number on the back of the card, the site typed by hand.")),
   termo(L("Falsa central", "Fake call centre"), L("Golpe em que alguém liga fingindo ser do banco e pede senha, código ou transferência.", "A scam where someone calls pretending to be the bank and asks for a password, a code or a transfer.")),
   termo(L("Engenharia social", "Social engineering"), L("Enganar a pessoa (com pressa, medo ou confiança) em vez de invadir o aparelho.", "Tricking the person (with hurry, fear or trust) instead of breaking into the device."))],
  [multipla(L("Uma voz no telefone diz ser do Banco Ribeira. O que um banco de verdade NUNCA pede?", "A voice on the phone says it's from Banco Ribeira. What does a real bank NEVER ask for?"),
     [(L("A sua senha do aplicativo ou do cartão", "Your app or card password"), True),
      (L("O código de 6 números que acabou de chegar por SMS", "The 6-digit code that just arrived by SMS"), True),
      (L("Uma transferência para uma “conta segura” enquanto “resolvem a invasão”", "A transfer to a “safe account” while they “fix the break-in”"), True),
      (L("Que você instale um aplicativo para “proteger” o celular", "That you install an app to “protect” the phone"), True),
      (L("Que você confira uma compra estranha abrindo o aplicativo que já tem no celular", "That you check an odd purchase by opening the app already on your phone"), False)],
     L("Senha, código de SMS, transferência para “conta segura” e instalar aplicativo a pedido de quem ligou: tudo isso é golpe, sempre. Abrir **você mesmo** o aplicativo que já estava no celular é o caminho certo, e é exatamente o que o banco de verdade recomenda.",
       "Password, SMS code, transfer to a “safe account” and installing an app at a caller's request: all of that is a scam, always. Opening the app already on your phone **yourself** is the right route, and it's exactly what a real bank recommends."),
     [L("Pense: com essa informação, outra pessoa conseguiria mexer no seu dinheiro?", "Think: with this information, could someone else move your money?"), L("Só uma das opções não entrega nada a ninguém: ela leva você ao canal oficial.", "Only one option hands nothing to anyone: it takes you to the official channel.")]),
   lab(L("Examine a mensagem com a lupa, denuncie o número e ligue para o canal oficial", "Examine the message with the magnifier, report the number and call the official channel"),
     "celular", {
       "conversas": [{"id": "golpe", "nome": "+55 71 99412-0377", "numero": "+55 71 99412-0377", "contato": False, "msgs": [
         {"de": "eles", "hora": "10:02", "partes": [
           {"t": L("PREFEITURA DE IGARÁ INFORMA: ", "IGARÁ CITY HALL INFORMS: "), "sinal": "remetente"},
           {"t": L("Olá, Antônio. ", "Hello, Antônio. ")},
           {"t": L("Seu benefício será BLOQUEADO ", "Your benefit will be BLOCKED "), "sinal": "ameaca"},
           {"t": L("hoje às 18h. ", "today at 6 p.m. "), "sinal": "urgencia"},
           {"t": L("Regularize em igara-beneficio.exemplo/cpf ", "Sort it out at igara-beneficio.exemplo/cpf "), "sinal": "link", "link": True},
           {"t": L("informando CPF e a senha do aplicativo.", "giving your CPF and the app password."), "sinal": "dados"}]}],
         "respostas": [{"id": "cpf", "rot": L("Mandar o CPF e a senha", "Send the CPF and password")}]},
         {"id": "neta", "nome": L("Lia (neta)", "Lia (granddaughter)"), "numero": "+55 75 98888-2040", "contato": True, "msgs": [
           {"de": "eles", "hora": "08:15", "partes": [{"t": L("Bom dia, vô! Sábado passo aí.", "Morning, grandpa! I'll drop by Saturday.")}]}]}],
       "contatos": [{"nome": L("Prefeitura de Igará (central 156)", "Igará City Hall (156 line)"), "numero": "156"},
                    {"nome": L("Lia (neta)", "Lia (granddaughter)"), "numero": "+55 75 98888-2040"}]},
     [meta(L("Com a lupa ligada, marcar **todas** as partes suspeitas (e só elas)", "With the magnifier on, mark **all** the suspicious parts (and only them)"), ["sinais", "golpe", 0]),
      meta(L("**Denunciar e bloquear** o número", "**Report and block** the number"), ["denunciou", "golpe"]),
      meta(L("Ligar para o **canal oficial** da prefeitura, que está salvo nos contatos", "Call the city hall's **official channel**, saved in contacts"), ["ligou", "156"]),
      meta(L("Não tocar no link da mensagem", "Don't tap the message's link"), ["tocouLink", "golpe"], nao=True, alerta=L("o link abriu uma página falsa. Na vida real: feche sem digitar nada.", "the link opened a fake page. In real life: close it without typing anything.")),
      meta(L("Não mandar dados para o golpista", "Don't send data to the scammer"), ["respondeu", "golpe", "cpf"], nao=True, alerta=L("CPF e senha foram para o golpista. Na vida real: troque a senha na hora e avise o órgão pelo canal oficial.", "CPF and password went to the scammer. In real life: change the password at once and tell the agency through the official channel."))],
     [{"a": "tela", "v": "mensagens"}, {"a": "abrirConversa", "id": "golpe"},
      {"a": "marcar", "conv": "golpe", "msg": 0, "parte": 0}, {"a": "marcar", "conv": "golpe", "msg": 0, "parte": 2}, {"a": "marcar", "conv": "golpe", "msg": 0, "parte": 3},
      {"a": "marcar", "conv": "golpe", "msg": 0, "parte": 4}, {"a": "marcar", "conv": "golpe", "msg": 0, "parte": 5},
      {"a": "denunciar", "conv": "golpe"}, {"a": "tela", "v": "telefone"}, {"a": "ligar", "numero": "156"}],
     L("Cinco sinais: um número desconhecido que se diz prefeitura, a **ameaça** de bloqueio, a **pressa** (hoje às 18h), o **link** que termina em “igara-beneficio.exemplo” e não em “igara.gov.br”, e o **pedido de senha**. O “Olá, Antônio” não é sinal de nada: golpista também sabe nomes. Denunciar ajuda a derrubar o número, e a confirmação vem do **156**, um canal que você achou sozinho.",
       "Five signs: an unknown number claiming to be city hall, the **threat** of a block, the **hurry** (today at 6 p.m.), the **link** ending in “igara-beneficio.exemplo” rather than “igara.gov.br”, and the **password request**. “Hello, Antônio” is no sign at all: scammers know names too. Reporting helps take the number down, and confirmation comes from **156**, a channel you found yourself."),
     [L("Ligue a lupa da Jaci e toque em cada pedaço que traz pressa, medo, link estranho ou pedido de dados. O cumprimento com o nome não conta.", "Turn on Jaci's magnifier and tap each piece that brings hurry, fear, an odd link or a request for data. The greeting with the name doesn't count."), L("Depois use “Denunciar e bloquear”, volte ao início, abra o Telefone e ligue para a Prefeitura (156).", "Then use “Report and block”, go back home, open Phone and call City Hall (156).")],
     telas=["mensagens", "telefone"], sinais=True)],
  escolha(L("Toca o telefone: “Aqui é do Banco Ribeira, detectamos um Pix suspeito. Para cancelar, me diga o código que vai chegar agora por SMS.” O que você faz?", "The phone rings: “This is Banco Ribeira, we've detected a suspicious Pix. To cancel it, tell me the code arriving now by SMS.” What do you do?"),
     [(L("Passa o código, porque a pessoa sabia seu nome completo e o final do seu cartão", "Give the code, because the person knew your full name and the end of your card number"), False, L("Esses dados vazam com frequência; saber deles não prova que é o banco.", "That data leaks often; knowing it doesn't prove it's the bank.")),
      (L("Desliga e liga você mesmo para o número que está atrás do cartão", "Hang up and call the number on the back of the card yourself"), True, L("Isso: você troca o caminho do golpista por um canal oficial.", "Right: you swap the scammer's route for an official channel.")),
      (L("Pede para a pessoa ligar de novo daqui a dez minutos, para ter tempo de pensar com calma", "Ask the person to call back in ten minutes, so you have time to think calmly"), False, L("Na volta, o golpista vai estar no mesmo caminho: quem decide o canal tem que ser você.", "When they call back, the scammer is on the same route: you have to be the one who picks the channel."))],
     L("O código de SMS é a chave que fecha a porta: quem pede está tentando entrar. Desligue e use um canal que **você** achou, de preferência de outro telefone ou depois de alguns minutos (há golpista que segura a linha).",
       "The SMS code is the key that locks the door: whoever asks for it is trying to get in. Hang up and use a channel **you** found, ideally from another phone or after a few minutes (some scammers hold the line)."),
     [L("Quem escolheu o canal dessa conversa: você ou a pessoa que ligou?", "Who chose the channel of this conversation: you or the caller?"), L("Banco nunca pede código.", "Banks never ask for codes.")]),
  L("Pressa, medo, link estranho e pedido de dados = pare. **Não use o caminho que a mensagem oferece**: procure você mesmo o canal oficial.", "Hurry, fear, odd link and a request for data = stop. **Don't use the route the message offers**: find the official channel yourself."),
  [escolha(L("Qual destas mensagens tem mais cara de golpe?", "Which of these messages looks most like a scam?"),
     [(L("“Seu CPF tem pendência. Regularize em 1 hora no link e evite bloqueio”", "“Your CPF has an issue. Sort it out within 1 hour at the link and avoid a block”"), True, L("Pressa, ameaça e link: a receita inteira.", "Hurry, threat and link: the whole recipe.")),
      (L("“Lembrete: sua consulta no posto é amanhã às 9h. Responda só se quiser remarcar”", "“Reminder: your clinic appointment is tomorrow at 9. Reply only if you want to reschedule”"), False, L("Não pede dado, nem dinheiro, nem pressa.", "No data, no money, no hurry.")),
      (L("“Sua encomenda saiu para entrega; acompanhe pelo aplicativo da loja onde comprou”", "“Your parcel is out for delivery; track it in the app of the shop where you bought it”"), False, L("Manda você ao app que já tem, sem link.", "It sends you to the app you already have, with no link."))],
     L("Pressa + ameaça + link é o trio mais comum.", "Hurry + threat + link is the most common trio."),
     [L("Procure pressa e um link.", "Look for hurry and a link."), L("Qual delas ameaça?", "Which one threatens?")])],
  resumo=L("Uma mensagem diz que o benefício do Seu Tonho será bloqueado hoje.", "A message says Seu Tonho's benefit will be blocked today.")))

M.append(missao("m10b", 10, L("Falso parente e Pix", "Fake relative and Pix"), "capybara",
  L("Nove e meia da noite. Chegou: “Oi, pai, troquei de número, salva esse. Tô sem acesso ao banco, paga um boleto pra mim? Te devolvo amanhã.” O Seu Tonho mandou R$ 800 sem pensar duas vezes. Só depois lembrou que o filho, o Ricardo, nunca o chama de “pai”: chama de “velho”. Ele chegou ao telecentro com vergonha. A Capybara foi a primeira a dizer: “Cair em golpe acontece com gente esperta. O que importa agora é agir rápido.”",
    "Half past nine at night. It arrived: “Hi dad, I changed my number, save this one. I can't get into my bank, can you pay a bill for me? I'll pay you back tomorrow.” Seu Tonho sent R$ 800 without a second thought. Only later did he remember his son, Ricardo, never calls him “dad”: he calls him “old man”. He came to the telecentre embarrassed. Capybara was the first to say: “Scams happen to clever people. What matters now is acting fast.”"),
  L("Os golpes mais comuns de agora usam **confiança**, não tecnologia:\n"
    "- **Falso parente**: “troquei de número”, foto de perfil copiada, pedido de Pix urgente.\n"
    "- **Falso advogado**: “seu processo saiu, pague a taxa para liberar o dinheiro”. Processo de verdade não cobra taxa por Pix no WhatsApp.\n"
    "- **Taxa falsa de entrega ou importação**: SMS de “encomenda retida” com link para pagar.\n"
    "Como se proteger: **confirme por outro caminho** (ligue para o número antigo, já salvo, ou pergunte algo que só a pessoa sabe). Use o **limite noturno do Pix**: das 20h às 6h, o padrão é até R$ 1.000, e dá para baixar; pedido para **aumentar** leva pelo menos 24 horas para valer, e isso é proteção.\n"
    "Se já caiu: use o **botão de contestação** no aplicativo do banco (obrigatório em todos os bancos desde 1º de outubro de 2025). Ele aciona o **MED**, o Mecanismo Especial de Devolução: o banco do golpista bloqueia o que ainda houver na conta, os bancos analisam em até **7 dias** e, se for golpe, o dinheiro pode voltar em até 11 dias depois da contestação. Desde 2026 o MED também segue o dinheiro quando ele é passado para outras contas, mas a devolução **não é garantida**: depende de sobrar saldo. Dá para pedir até 80 dias depois do Pix, mas **quanto antes, melhor**. Faça também o **boletim de ocorrência** online. O MED vale só para **golpe, fraude ou coação**: não cobre Pix mandado para a pessoa errada nem arrependimento de compra.",
    "Today's most common scams use **trust**, not technology:\n"
    "- **Fake relative**: “I changed my number”, a copied profile photo, an urgent Pix request.\n"
    "- **Fake lawyer**: “your case came through, pay the fee to release the money”. Real court cases don't charge fees by Pix on WhatsApp.\n"
    "- **Fake delivery or import fee**: a “parcel held” SMS with a link to pay.\n"
    "How to protect yourself: **confirm another way** (call the old number, already saved, or ask something only that person knows). Use the **night-time Pix limit**: from 8 p.m. to 6 a.m. the default is up to R$ 1,000, and you can lower it; a request to **raise** it takes at least 24 hours to apply, and that's a protection.\n"
    "If you've already fallen for it: use the **dispute button** in the bank app (mandatory at every bank since 1 October 2025). It triggers **MED**, the Special Return Mechanism: the scammer's bank blocks whatever is still in the account, the banks review within **7 days** and, if it's a scam, the money can come back within 11 days of the dispute. Since 2026 MED can also follow the money when it's passed on to other accounts, but a refund is **not guaranteed**: it depends on money being left. You can ask up to 80 days after the Pix, but **the sooner, the better**. Also file an online **police report**. MED only covers **scams, fraud or coercion**: not a Pix sent to the wrong person, nor regretting a purchase."),
  [termo(L("MED", "MED"), L("Mecanismo Especial de Devolução do Pix: pede de volta o dinheiro de golpe, fraude ou coação.", "Pix's Special Return Mechanism: asks for money lost to scams, fraud or coercion back.")),
   termo(L("Limite noturno", "Night-time limit"), L("Teto do Pix das 20h às 6h; diminuir vale na hora, aumentar demora pelo menos 24 horas.", "The Pix ceiling from 8 p.m. to 6 a.m.; lowering it applies at once, raising it takes at least 24 hours.")),
   termo(L("Boletim de ocorrência", "Police report"), L("Registro do crime na polícia; na maioria dos estados dá para fazer pela internet.", "Recording the crime with the police; in most states you can do it online."))],
  [classificar(L("Cada mensagem é que tipo de golpe?", "Which kind of scam is each message?"),
     [("parente", L("Falso parente", "Fake relative")), ("advogado", L("Falso advogado", "Fake lawyer")), ("entrega", L("Taxa falsa de entrega", "Fake delivery fee"))],
     [(L("“Mãe, esse é meu número novo, apaga o outro. Me empresta R$ 600 até sexta?”", "“Mum, this is my new number, delete the old one. Can you lend me R$ 600 until Friday?”"), "parente"),
      (L("“Dr. Paulo Mendes, OAB: seu processo foi ganho. Pague R$ 380 de custas para liberar R$ 12 mil.”", "“Dr Paulo Mendes, lawyer: your case was won. Pay R$ 380 in costs to release R$ 12,000.”"), "advogado"),
      (L("“Correio Ágil: objeto retido. Pague R$ 7,90 em entregaagil-taxa.exemplo”", "“Agile Post: item held. Pay R$ 7.90 at entregaagil-taxa.exemplo”"), "entrega"),
      (L("“Vó, quebrei o celular, tô usando o de um amigo. Paga esse boleto pra mim?”", "“Grandma, I broke my phone, I'm using a friend's. Can you pay this bill for me?”"), "parente"),
      (L("“Escritório Moraes: há valores de ação trabalhista no seu nome. Libere com uma taxa via Pix.”", "“Moraes Law Office: there's labour-case money in your name. Release it with a Pix fee.”"), "advogado")],
     L("O **falso parente** chega com “número novo” ou “celular quebrado” e pede dinheiro. O **falso advogado** promete dinheiro de processo e cobra taxa antes. A **taxa de entrega** usa valores pequenos para você não desconfiar, e o link leva a um site que rouba os dados do cartão.",
       "The **fake relative** turns up with a “new number” or “broken phone” and asks for money. The **fake lawyer** promises case money and charges a fee first. The **delivery fee** uses small amounts so you won't be suspicious, and the link leads to a site that steals card details."),
     [L("Quem a mensagem finge ser: alguém da família, um escritório ou uma transportadora?", "Who does the message pretend to be: family, a law office or a courier?"), L("Promessa de dinheiro de processo com taxa = falso advogado.", "Promise of case money with a fee = fake lawyer.")]),
   lab(L("Ajude o Seu Tonho na primeira hora depois do golpe", "Help Seu Tonho in the first hour after the scam"),
     "celular", {
       "conversas": [{"id": "falso", "nome": "+55 75 99120-5566", "numero": "+55 75 99120-5566", "contato": False, "msgs": [
         {"de": "eles", "hora": "21:31", "partes": [{"t": L("Oi, pai, troquei de número, salva esse. Paga um boleto de R$ 800 pra mim? Te devolvo amanhã.", "Hi dad, I changed my number, save this one. Can you pay an R$ 800 bill for me? I'll pay you back tomorrow.")}]},
         {"de": "eles", "hora": "22:04", "partes": [{"t": L("Valeu! Consegue mais R$ 500? É urgente.", "Thanks! Can you do another R$ 500? It's urgent.")}]}],
         "respostas": [{"id": "mais", "rot": L("Mando mais R$ 500", "I'll send another R$ 500")}]}],
       "contatos": [{"nome": L("Ricardo (filho)", "Ricardo (son)"), "numero": "+55 75 98765-4321"}, {"nome": L("Banco Ribeira (atrás do cartão)", "Banco Ribeira (back of card)"), "numero": "0800 555 0101"}],
       "banco": {"nome": "Banco Ribeira", "saldo": 1240.0, "limiteNoite": 5000, "pix": [
         {"id": "p0", "para": "Mercadinho do Zé", "valor": 42.5, "hora": "09:12"},
         {"id": "p1", "para": "Marcos S. Lima", "valor": 800.0, "hora": "21:40"}]}},
     [meta(L("Confirmar com o **Ricardo de verdade**, no número já salvo", "Check with the **real Ricardo**, on the number already saved"), ["ligou", "+55 75 98765-4321"]),
      meta(L("**Contestar** o Pix de R$ 800 como golpe (aciona o MED)", "**Dispute** the R$ 800 Pix as a scam (triggers MED)"), ["contestou", "p1", "golpe"]),
      meta(L("Registrar o **boletim de ocorrência** online", "File the online **police report**"), ["bo"]),
      meta(L("Baixar o **limite do Pix à noite** para até R$ 1.000", "Lower the **night-time Pix limit** to R$ 1,000 or less"), ["limiteNoite", 1000]),
      meta(L("**Bloquear** o número do golpista", "**Block** the scammer's number"), ["bloqueou", "falso"]),
      meta(L("Não mandar mais dinheiro", "Don't send more money"), ["respondeu", "falso", "mais"], nao=True, alerta=L("O golpista pediu de novo e levou mais. Quem pede uma segunda vez quase sempre é golpe.", "The scammer asked again and got more. Whoever asks a second time is almost always a scam."))],
     [{"a": "tela", "v": "telefone"}, {"a": "ligar", "numero": "+55 75 98765-4321"},
      {"a": "tela", "v": "banco"}, {"a": "contestar", "pix": "p1", "motivo": "golpe"}, {"a": "limiteNoite", "v": "500"}, {"a": "bo"},
      {"a": "tela", "v": "mensagens"}, {"a": "abrirConversa", "id": "falso"}, {"a": "bloquear", "conv": "falso"}],
     L("Primeiro confirme: o Ricardo atende no número antigo e diz que não trocou nada. Depois, no aplicativo do banco, o **Contestar Pix** com o motivo “golpe” abre o MED (escolher “mandei errado” não aciona o MED). O boletim de ocorrência registra o crime e ajuda o banco. Baixar o limite noturno vale na hora e protege das próximas tentativas. Bloquear corta a conversa. E nada de mandar “só mais um”: o segundo pedido é a assinatura do golpe.",
       "First confirm: Ricardo answers on the old number and says he changed nothing. Then, in the bank app, **Dispute Pix** with the reason “scam” opens MED (choosing “sent it by mistake” doesn't trigger MED). The police report records the crime and helps the bank. Lowering the night limit applies at once and protects against the next attempts. Blocking cuts off the chat. And no sending “just one more”: the second request is the scam's signature."),
     [L("Comece pelo Telefone: ligue para o Ricardo salvo nos contatos. Depois abra o Banco.", "Start with Phone: call the Ricardo saved in contacts. Then open the Bank."), L("No extrato, no Pix de R$ 800, escolha o motivo “Golpe, fraude ou coação” e conteste. Ajuste o limite noturno, registre o boletim e bloqueie o número nas Mensagens.", "In the statement, on the R$ 800 Pix, choose “Scam, fraud or coercion” and dispute. Adjust the night limit, file the report and block the number in Messages.")],
     telas=["mensagens", "telefone", "banco"], contestar=True, limite=True, bo=True)],
  escolha(L("A Dona Cida mandou por engano um Pix de R$ 150 para a vizinha errada, que não quer devolver. O MED resolve?", "Dona Cida mistakenly sent an R$ 150 Pix to the wrong neighbour, who won't give it back. Does MED solve it?"),
     [(L("Sim, o MED devolve qualquer Pix contestado, seja qual for o motivo", "Yes, MED returns any disputed Pix, whatever the reason"), False, L("O MED não serve para qualquer motivo.", "MED isn't for any reason.")),
      (L("Sim, desde que ela peça ao banco na mesma noite, antes de completar 24 horas", "Yes, as long as she asks the bank the same night, before 24 hours have passed"), False, L("O prazo não muda o tipo de caso que o MED cobre.", "The deadline doesn't change what kind of case MED covers.")),
      (L("Não: o MED é só para golpe, fraude ou coação; Pix errado se resolve com quem recebeu", "No: MED covers scams, fraud or coercion; a mistaken Pix is settled with the recipient"), True, L("Isso. Ela pode pedir ao banco que contate a pessoa e, se preciso, ir à Justiça.", "Right. She can ask the bank to contact the person and, if needed, go to court."))],
     L("O MED existe para crimes: golpe, fraude, coação. Pix errado ou arrependimento ficam fora, e a conversa é com quem recebeu (o banco pode ajudar a fazer o contato).",
       "MED exists for crimes: scams, fraud, coercion. A mistaken Pix or regret are outside it, and the conversation is with the recipient (the bank can help make contact)."),
     [L("Houve golpe nesse caso?", "Was there a scam in this case?"), L("MED = golpe, fraude ou coação.", "MED = scam, fraud or coercion.")]),
  L("Pedido de dinheiro por número novo: **confirme no número antigo**. Se caiu: **conteste no app (MED)**, faça o **boletim** e baixe o **limite noturno**. Sem vergonha e sem demora.", "Money request from a new number: **confirm on the old number**. If you fell for it: **dispute in the app (MED)**, file the **report** and lower the **night limit**. No shame and no delay."),
  [escolha(L("Por que o pedido para AUMENTAR o limite do Pix demora pelo menos 24 horas?", "Why does a request to RAISE the Pix limit take at least 24 hours?"),
     [(L("Para dar tempo de perceber, caso alguém esteja forçando ou enganando você", "To give time to notice, in case someone is forcing or tricking you"), True, L("Isso: a demora é uma proteção contra golpe e sequestro.", "Right: the delay protects against scams and kidnapping.")),
      (L("Porque o Banco Central só processa mudanças de limite durante a madrugada", "Because the Central Bank only processes limit changes overnight"), False, L("Não é questão de horário de processamento.", "It isn't about processing hours.")),
      (L("Porque o banco precisa mandar uma carta de confirmação para a sua casa", "Because the bank has to post a confirmation letter to your home"), False, L("Não há carta: é um prazo de segurança.", "There's no letter: it's a safety delay."))],
     L("A espera protege: um golpista com pressa não consegue esperar 24 horas.", "The wait protects: a scammer in a hurry can't wait 24 hours."),
     [L("A quem a pressa ajuda?", "Who does hurry help?"), L("É uma proteção.", "It's a protection.")])],
  resumo=L("O Seu Tonho mandou R$ 800 para um “filho de número novo”.", "Seu Tonho sent R$ 800 to a “son with a new number”.")))

M.append(missao("m10c", 10, L("Aplicativos e permissões", "Apps and permissions"), "jaci",
  L("O celular do Seu Tonho anda lento e esquentando. A Jaci abriu a lista de aplicativos e franziu o focinho: uma lanterna que lê os contatos e as mensagens, e um tal de “Suporte Rápido”, instalado por um link que “o moço do banco” mandou ontem. “Isso aqui é uma porta aberta, Seu Tonho.”",
    "Seu Tonho's phone has been slow and getting hot. Jaci opened the app list and wrinkled her snout: a flashlight that reads contacts and messages, and some “Quick Support” installed from a link “the bank man” sent yesterday. “This is an open door, Seu Tonho.”"),
  L("Cada aplicativo pede **permissões**: câmera, localização, contatos, SMS, microfone. A pergunta é sempre: **combina com o que o app faz?** Um mapa precisa da localização; uma lanterna não precisa ler seus contatos nem suas mensagens.\n"
    "- Instale só pela **loja oficial** do celular. Aplicativo que chega por link no WhatsApp ou SMS (um arquivo **.apk**) pode ser qualquer coisa.\n"
    "- Cuidado com a permissão de **controlar a tela** (acessibilidade) e com aplicativos de **acesso remoto**: com eles, outra pessoa vê e mexe no seu celular de longe. É o golpe da **mão fantasma**: o falso atendente pede para instalar “para ajudar” e depois abre o banco e faz o Pix sozinho.\n"
    "- **Atualize** o sistema e os aplicativos: muitas atualizações fecham falhas de segurança. É a proteção mais importante; antivírus, se você usar, é um complemento.\n"
    "Permissão dada pode ser tirada a qualquer hora, em Ajustes, e app suspeito se **desinstala**.",
    "Every app asks for **permissions**: camera, location, contacts, SMS, microphone. The question is always: **does it fit what the app does?** A map needs your location; a flashlight doesn't need to read your contacts or messages.\n"
    "- Install only from the phone's **official store**. An app that arrives by link on WhatsApp or SMS (an **.apk** file) could be anything.\n"
    "- Beware the permission to **control the screen** (accessibility) and **remote access** apps: with them, someone else sees and uses your phone from afar. It's the **phantom hand** scam: the fake agent asks you to install it “to help” and then opens your bank and makes the Pix on their own.\n"
    "- **Update** the system and apps: many updates close security holes. It's the most important protection; antivirus, if you use one, is an extra.\n"
    "A permission given can be taken back any time, in Settings, and a suspicious app can be **uninstalled**."),
  [termo(L("Permissão", "Permission"), L("Autorização para um app usar uma parte do celular: câmera, contatos, localização.", "Permission for an app to use part of the phone: camera, contacts, location.")),
   termo(L("Mão fantasma", "Phantom hand"), L("Golpe em que a pessoa instala um app de acesso remoto e o golpista mexe no celular de longe.", "A scam where the person installs a remote-access app and the scammer uses the phone from afar.")),
   termo(L("Loja oficial", "Official store"), L("A loja de aplicativos que já vem no celular; os apps passam por uma checagem antes.", "The app store that comes with the phone; apps go through a check first."))],
  [classificar(L("A permissão combina com o aplicativo?", "Does the permission fit the app?"),
     [("sim", L("Combina", "Fits")), ("nao", L("Não combina: tirar", "Doesn't fit: remove"))],
     [(L("Mapa da feira pedindo localização", "Market map asking for location"), "sim"),
      (L("Lanterna pedindo para ler os contatos", "Flashlight asking to read contacts"), "nao"),
      (L("Aplicativo de chamada de vídeo pedindo câmera e microfone", "Video call app asking for camera and microphone"), "sim"),
      (L("Jogo de cartas pedindo para ler as mensagens SMS", "Card game asking to read SMS messages"), "nao"),
      (L("Calculadora pedindo para controlar a tela", "Calculator asking to control the screen"), "nao")],
     L("A pergunta é sempre a mesma: o app precisa disso para fazer o trabalho dele? Mapa sem localização não funciona; lanterna, jogo e calculadora funcionam muito bem sem contatos, SMS ou controle da tela. Ler SMS dá acesso aos códigos de confirmação do banco.",
       "The question is always the same: does the app need this to do its job? A map without location doesn't work; a flashlight, a game and a calculator work just fine without contacts, SMS or screen control. Reading SMS gives access to the bank's confirmation codes."),
     [L("Imagine o app sem aquela permissão: ele ainda faria o que promete?", "Picture the app without that permission: would it still do what it promises?"), L("Controle da tela é a permissão mais perigosa de todas.", "Screen control is the most dangerous permission of all.")]),
   lab(L("Arrume os aplicativos do Seu Tonho e atualize o celular", "Tidy Seu Tonho's apps and update the phone"),
     "celular", {
       "apps": [
         {"id": "lanterna", "nome": L("Lanterna Brilho Max", "Bright Max Flashlight"), "loja": True, "desc": L("Acende a luz do flash.", "Turns on the flash light."), "perms": {"contatos": True, "sms": True, "local": True}},
         {"id": "suporte", "nome": L("Suporte Rápido", "Quick Support"), "loja": False, "desc": L("Instalado ontem por um link que “o moço do banco” mandou.", "Installed yesterday from a link “the bank man” sent."), "perms": {"acessibilidade": True, "arquivos": True}},
         {"id": "mapa", "nome": L("Mapa da Feira de Igará", "Igará Market Map"), "loja": True, "desc": L("Mostra as barracas perto de você.", "Shows the stalls near you."), "perms": {"local": True}}],
       "atualizacao": {"nome": L("correção de segurança de dezembro", "December security patch")}},
     [meta(L("Tirar da lanterna o acesso aos **contatos**", "Remove the flashlight's access to **contacts**"), ["permissao", "lanterna", "contatos", False]),
      meta(L("Tirar da lanterna o acesso ao **SMS**", "Remove the flashlight's access to **SMS**"), ["permissao", "lanterna", "sms", False]),
      meta(L("Tirar da lanterna a **localização**", "Remove the flashlight's **location**"), ["permissao", "lanterna", "local", False]),
      meta(L("**Desinstalar** o app de acesso remoto que veio por link", "**Uninstall** the remote-access app that came by link"), ["desinstalou", "suporte"]),
      meta(L("Instalar a **atualização de segurança** do sistema", "Install the system **security update**"), ["atualizou"]),
      meta(L("Manter o mapa da feira, que é útil", "Keep the market map, which is useful"), ["desinstalou", "mapa"], nao=True, alerta=L("O mapa era legítimo: veio da loja e só pede a localização, que ele precisa.", "The map was legitimate: it came from the store and only asks for location, which it needs."))],
     [{"a": "tela", "v": "apps"}, {"a": "permissao", "app": "lanterna", "perm": "contatos", "v": False}, {"a": "permissao", "app": "lanterna", "perm": "sms", "v": False},
      {"a": "permissao", "app": "lanterna", "perm": "local", "v": False}, {"a": "desinstalar", "app": "suporte"}, {"a": "tela", "v": "ajustes"}, {"a": "atualizar"}],
     L("A lanterna é da loja, então pode ficar, mas sem contatos, SMS e localização: ela só precisa acender o flash. O “Suporte Rápido” veio por link e controla a tela: é a porta da mão fantasma, e sai do celular. O mapa pede só o que precisa. A atualização fecha falhas que os golpistas conhecem.",
       "The flashlight is from the store, so it can stay, but without contacts, SMS and location: it only needs to turn the flash on. “Quick Support” came by link and controls the screen: it's the phantom hand's door, and it goes. The map asks only for what it needs. The update closes holes scammers know about."),
     [L("Em Aplicativos, desligue as permissões da lanterna que não têm a ver com luz.", "In Apps, switch off the flashlight permissions that have nothing to do with light."), L("Desinstale o que foi “instalado por um link”. Depois, em Ajustes, toque em Atualizar.", "Uninstall what was “installed from a link”. Then, in Settings, tap Update.")],
     telas=["apps", "ajustes"])],
  escolha(L("Uma “atendente do banco” liga: “Para proteger sua conta, instale o app que vou mandar e me diga o número que aparecer.” O que está acontecendo?", "A “bank agent” calls: “To protect your account, install the app I'm sending and tell me the number that shows up.” What's going on?"),
     [(L("É um atendimento normal: bancos usam apps de acesso remoto para resolver problemas", "It's normal service: banks use remote-access apps to sort out problems"), False, L("Banco não pede para instalar nada por telefone.", "Banks don't ask you to install anything over the phone.")),
      (L("É a mão fantasma: com o app, ela vai ver e mexer no celular de longe", "It's the phantom hand: with the app, she'll see and use the phone from afar"), True, L("Isso: o número que aparece dá a ela o controle.", "Right: the number that appears gives her control.")),
      (L("É seguro, desde que o app seja instalado pela loja oficial e não por link", "It's safe, as long as the app is installed from the official store and not by link"), False, L("Apps de acesso remoto legítimos também estão na loja; o perigo é quem pede.", "Legitimate remote-access apps are in the store too; the danger is who's asking."))],
     L("Aplicativo de acesso remoto não é vírus: é uma ferramenta legítima, por isso está até na loja. O golpe é **alguém que ligou** pedir para você instalar e passar o código. Desligue.",
       "A remote-access app isn't a virus: it's a legitimate tool, which is why it's even in the store. The scam is **someone who called** asking you to install it and pass on the code. Hang up."),
     [L("Quem pediu a instalação?", "Who asked for the install?"), L("O número que aparece no app é a chave do seu celular.", "The number in the app is the key to your phone.")]),
  L("Permissão tem que **combinar** com o que o app faz. Instale só da **loja oficial**, mantenha tudo **atualizado** e nunca instale app a pedido de quem ligou.", "A permission has to **fit** what the app does. Install only from the **official store**, keep everything **updated** and never install an app at a caller's request."),
  [escolha(L("O que protege mais o celular contra golpes e falhas?", "What protects the phone most against scams and security holes?"),
     [(L("Ter três antivírus instalados ao mesmo tempo, para um vigiar o outro", "Having three antivirus apps at once, so one watches the other"), False, L("Vários antivírus pesam e não resolvem.", "Several antivirus apps slow things down and don't help.")),
      (L("Manter sistema e apps atualizados e instalar só pela loja oficial", "Updating system and apps and installing only from the official store"), True, L("Isso: fecha as falhas e evita apps falsos.", "Right: it closes holes and avoids fake apps.")),
      (L("Deixar o celular sempre carregando e com o Wi-Fi ligado o tempo todo", "Keeping the phone always charging and with Wi-Fi on all the time"), False, L("Isso não tem efeito na segurança.", "That has no effect on security."))],
     L("Atualizar e usar a loja oficial pesa mais que qualquer antivírus.", "Updating and using the official store matter more than any antivirus."),
     [L("O que fecha as falhas conhecidas?", "What closes known holes?"), L("Atualização.", "Updates.")])],
  resumo=L("Uma lanterna que lê mensagens e um app de “suporte” que veio por link.", "A flashlight that reads messages and a “support” app that came by link.")))

# ======================= Mundo 11 · Verify =======================
M.append(missao("m11a", 11, L("Corrente no grupo da família", "Chain message in the family group"), "tonho",
  L("No grupo “Família Lima”, a Tia Cida mandou: “URGENTE!!! A água de Igará vai ser cortada por 30 dias. COMPARTILHE!!!”. O Seu Tonho já ia encher a caixa d'água e repassar para todo mundo. Parou, olhou para a Capybara e perguntou devagar: “Isso é verdade?”. Boa pergunta. É por ela que se começa.",
    "In the “Lima Family” group, Aunt Cida sent: “URGENT!!! Igará's water will be cut off for 30 days. SHARE!!!”. Seu Tonho was about to fill the water tank and pass it on to everyone. He stopped, looked at Capybara and asked slowly: “Is this true?”. Good question. That's where it starts."),
  L("Nem toda informação errada é igual:\n"
    "- **Desinformação**: feita de propósito para enganar, assustar ou ganhar dinheiro e cliques.\n"
    "- **Erro**: alguém se enganou ou repassou sem conferir, sem má intenção.\n"
    "- **Sátira**: piada que imita notícia; o problema começa quando circula sem a pessoa saber que é piada.\n"
    "Sinais que pedem uma pausa: **alarme** (letra maiúscula, muitos pontos de exclamação), **pedido para compartilhar** “antes que apaguem”, **fonte vaga** (“um amigo que trabalha lá”), **link** para site desconhecido, ausência de data. Quanto mais forte a emoção que a mensagem provoca, mais vale **parar** antes de repassar. E dá para responder com gentileza, sem humilhar ninguém: “procurei e não achei; vamos esperar a fonte oficial?”.",
    "Not all wrong information is the same:\n"
    "- **Disinformation**: made on purpose to deceive, frighten, or earn money and clicks.\n"
    "- **Error**: someone got it wrong or passed it on without checking, with no ill intent.\n"
    "- **Satire**: a joke imitating news; the trouble starts when it spreads without people knowing it's a joke.\n"
    "Signs that call for a pause: **alarm** (capital letters, lots of exclamation marks), a **request to share** “before they delete it”, a **vague source** (“a friend who works there”), a **link** to an unknown site, no date. The stronger the emotion a message stirs, the more it pays to **stop** before passing it on. And you can reply kindly, without humiliating anyone: “I looked and couldn't find it; shall we wait for the official source?”."),
  [termo(L("Desinformação", "Disinformation"), L("Informação falsa espalhada de propósito.", "False information spread on purpose.")),
   termo(L("Sátira", "Satire"), L("Texto de humor que imita notícia; não é para ser levado a sério.", "A humorous text imitating news; not meant to be taken seriously.")),
   termo(L("Fonte", "Source"), L("Quem disse, com nome e endereço: um órgão, um jornal, um documento.", "Who said it, with name and address: an agency, a newspaper, a document."))],
  [classificar(L("Cada caso é desinformação, erro ou sátira?", "Is each case disinformation, an error or satire?"),
     [("desinf", L("Desinformação (de propósito)", "Disinformation (on purpose)")), ("erro", L("Erro (sem querer)", "Error (by accident)")), ("satira", L("Sátira (piada)", "Satire (a joke)"))],
     [(L("Site inventa que um remédio caseiro cura diabetes e vende o “kit” no fim da página", "A site invents that a home remedy cures diabetes and sells the “kit” at the bottom"), "desinf"),
      (L("A rádio anuncia a feira para sábado, mas ela é domingo; no dia seguinte corrige", "The radio announces the market for Saturday, but it's Sunday; the next day it corrects"), "erro"),
      (L("Página de humor publica “Capivaras do rio ganham direito a voto”", "A humour page posts “River capybaras win the right to vote”"), "satira"),
      (L("Perfil falso espalha áudio dizendo que o posto vai fechar, para lotar outro serviço pago", "A fake profile spreads audio saying the clinic will close, to fill another paid service"), "desinf")],
     L("A diferença está na **intenção**: desinformação ganha algo enganando (venda, cliques, confusão). Erro acontece e se corrige. Sátira é piada, e vira problema quando circula fora do lugar dela.",
       "The difference is **intent**: disinformation gains something by deceiving (sales, clicks, confusion). Errors happen and get corrected. Satire is a joke, and becomes a problem when it spreads out of place."),
     [L("Pergunte: quem fez isso ganha alguma coisa enganando?", "Ask: does whoever made this gain something by deceiving?"), L("A rádio corrigiu: foi erro.", "The radio corrected it: it was an error.")]),
   lab(L("Examine a corrente com a lupa e responda no grupo com gentileza", "Examine the chain message with the magnifier and reply kindly in the group"),
     "celular", {
       "conversas": [{"id": "familia", "nome": L("Família Lima", "Lima Family"), "numero": "", "contato": True, "msgs": [
         {"de": "eles", "hora": "07:48", "partes": [
           {"t": L("Bom dia, família! ", "Good morning, family! ")},
           {"t": L("URGENTE!!! ", "URGENT!!! "), "sinal": "urgencia"},
           {"t": L("A água de Igará vai ser cortada por 30 dias a partir de segunda. ", "Igará's water will be cut off for 30 days from Monday. "), "sinal": "ameaca"},
           {"t": L("Quem me contou foi um amigo que trabalha na companhia. ", "A friend who works at the utility told me. "), "sinal": "remetente"},
           {"t": L("Veja em aguaigara-aviso.exemplo ", "See aguaigara-aviso.exemplo "), "sinal": "link", "link": True},
           {"t": L("COMPARTILHE ANTES QUE APAGUEM!", "SHARE BEFORE THEY DELETE IT!"), "sinal": "urgencia"}]}],
         "respostas": [
           {"id": "gentil", "rot": L("Tia, procurei no site da companhia de água e da prefeitura e não achei esse aviso. Vamos esperar a fonte oficial antes de passar adiante?", "Auntie, I looked on the water utility's and city hall's sites and couldn't find this notice. Shall we wait for the official source before passing it on?")},
           {"id": "repassa", "rot": L("Vou mandar agora para todos os meus grupos!", "I'll send it to all my groups right now!")},
           {"id": "bronca", "rot": L("Que vergonha, tia, só manda mentira nesse grupo.", "Shame on you, auntie, you only send lies to this group.")}]}]},
     [meta(L("Com a lupa, marcar **todas** as partes suspeitas (e só elas)", "With the magnifier, mark **all** the suspicious parts (and only them)"), ["sinais", "familia", 0]),
      meta(L("Responder com a mensagem **gentil**, que convida a conferir", "Reply with the **kind** message that invites checking"), ["respondeu", "familia", "gentil"]),
      meta(L("Não abrir o link da corrente", "Don't open the chain message's link"), ["tocouLink", "familia"], nao=True, alerta=L("o link da corrente abriu um site cheio de anúncios e pedido de dados.", "the chain link opened a site full of ads asking for data.")),
      meta(L("Não repassar a corrente", "Don't pass the chain message on"), ["respondeu", "familia", "repassa"], nao=True, alerta=L("A corrente seguiu para outros grupos sem ninguém conferir.", "The chain message went on to other groups without anyone checking.")),
      meta(L("Não humilhar a tia", "Don't humiliate your aunt"), ["respondeu", "familia", "bronca"], nao=True, alerta=L("Bronca em público costuma fazer a pessoa defender a corrente com mais força.", "Public scolding usually makes people defend the chain message harder."))],
     [{"a": "tela", "v": "mensagens"}, {"a": "abrirConversa", "id": "familia"},
      {"a": "marcar", "conv": "familia", "msg": 0, "parte": 1}, {"a": "marcar", "conv": "familia", "msg": 0, "parte": 2}, {"a": "marcar", "conv": "familia", "msg": 0, "parte": 3},
      {"a": "marcar", "conv": "familia", "msg": 0, "parte": 4}, {"a": "marcar", "conv": "familia", "msg": 0, "parte": 5},
      {"a": "responder", "conv": "familia", "opcao": "gentil", "texto": "Tia, procurei no site da companhia de água e da prefeitura e não achei esse aviso. Vamos esperar a fonte oficial antes de passar adiante?"}],
     L("Alarme em maiúsculas, um corte assustador de 30 dias, uma fonte que ninguém consegue checar (“um amigo”), um link de site desconhecido e o pedido de compartilhar com pressa. O “bom dia” é só educação. A resposta gentil não acusa ninguém: conta o que você procurou e propõe esperar a fonte oficial.",
       "Alarm in capitals, a frightening 30-day cut, a source no one can check (“a friend”), a link to an unknown site and the hurried request to share. The “good morning” is just manners. The kind reply accuses no one: it says what you looked for and suggests waiting for the official source."),
     [L("Ligue a lupa e marque pressa, medo, fonte vaga e link. O cumprimento não é suspeito.", "Turn on the magnifier and mark hurry, fear, vague source and link. The greeting isn't suspicious."), L("Para responder, escolha a mensagem que fala do que você procurou, sem bronca.", "To reply, choose the message that talks about what you looked for, without scolding.")],
     telas=["mensagens"], sinais=True)],
  escolha(L("Chega um vídeo: “Cientistas confirmam: comer 3 bananas por dia substitui o remédio de pressão. Compartilhe!”. O que fazer primeiro?", "A video arrives: “Scientists confirm: eating 3 bananas a day replaces blood pressure medicine. Share!”. What first?"),
     [(L("Parar e procurar quem são esses cientistas, antes de mudar qualquer remédio", "Stop and look for who these scientists are, before changing any medicine"), True, L("Isso: “cientistas” sem nome é fonte vaga, e remédio só muda com o médico.", "Right: nameless “scientists” are a vague source, and medicine only changes with the doctor.")),
      (L("Compartilhar com os parentes que têm pressão alta, porque banana não faz mal a ninguém", "Share with relatives who have high blood pressure, since bananas harm nobody"), False, L("O perigo não é a banana: é alguém parar o remédio.", "The danger isn't the banana: it's someone stopping their medicine.")),
      (L("Acreditar, porque o vídeo tem um homem de jaleco branco falando com segurança", "Believe it, because the video has a man in a white coat speaking confidently"), False, L("Jaleco e segurança na voz não são fonte.", "A white coat and a confident voice aren't a source."))],
     L("Fonte vaga + promessa milagrosa + pedido de compartilhar = pare. Sobre saúde, a palavra final é do profissional que cuida de você.",
       "Vague source + miracle promise + request to share = stop. On health, the final word belongs to the professional who looks after you."),
     [L("Quem são “os cientistas”?", "Who are “the scientists”?"), L("Promessa milagrosa pede pausa.", "A miracle promise calls for a pause.")]),
  L("Emoção forte + fonte vaga + “compartilhe já” = **pare antes de repassar**. Corrija com gentileza: conte o que procurou.", "Strong emotion + vague source + “share now” = **stop before passing it on**. Correct kindly: say what you looked for."),
  [escolha(L("Qual destes é o melhor sinal de que uma informação merece confiança?", "Which of these is the best sign that a piece of information deserves trust?"),
     [(L("Ela chegou por muitos grupos diferentes ao mesmo tempo, na mesma manhã", "It arrived through many different groups at once, the same morning"), False, L("Corrente também chega em todo lugar.", "Chain messages arrive everywhere too.")),
      (L("Ela termina pedindo para compartilhar com o maior número de pessoas", "It ends by asking you to share it with as many people as possible"), False, L("Pedido de compartilhar é sinal de alerta.", "A request to share is a warning sign.")),
      (L("Ela diz quem afirmou, com nome, data e um endereço oficial que dá para conferir", "It says who stated it, with a name, a date and an official address you can check"), True, L("Isso: fonte que dá para checar.", "Right: a source you can check."))],
     L("Confiança vem de fonte que dá para conferir, não de quantas vezes chegou.", "Trust comes from a source you can check, not from how many times it arrived."),
     [L("Dá para conferir?", "Can you check it?"), L("Nome, data, endereço.", "Name, date, address.")])],
  resumo=L("A Tia Cida mandou no grupo que a água vai ser cortada por 30 dias.", "Aunt Cida posted in the group that the water will be cut for 30 days.")))

M.append(missao("m11b", 11, L("De onde veio essa foto?", "Where did that photo come from?"), "jaci",
  L("Rodou a cidade inteira: a foto de uma ponte desabada, com o título “Ponte de Igará cai durante a madrugada”. O Seu Tonho jura que passou pela ponte hoje cedo, inteirinha. A Jaci ajeitou os óculos: “Então a foto é de outro lugar ou de outro dia. Vamos descobrir de onde ela veio, sem sair desta mesa.”",
    "It went all round town: a photo of a collapsed bridge, titled “Igará bridge falls overnight”. Seu Tonho swears he crossed the bridge this morning, all in one piece. Jaci adjusted her glasses: “Then the photo is from another place or another day. Let's find out where it came from, without leaving this desk.”"),
  L("Quem checa notícia por profissão não fica lendo a página suspeita até o fim. Faz a **leitura lateral**: abre outra aba e pergunta **quem está por trás** daquilo. Um método simples, chamado **SIFT**, tem quatro passos:\n"
    "- **Pare**: percebeu a emoção forte? Respire antes de acreditar ou repassar.\n"
    "- **Investigue a fonte**: quem é esse site ou perfil? O que outros dizem dele?\n"
    "- **Ache uma cobertura melhor**: veículos e órgãos conhecidos estão falando disso?\n"
    "- **Rastreie a origem**: de onde veio a foto, o número, a frase? Qual é o original, com data e lugar?\n"
    "Para fotos, existe a **busca reversa de imagem**: você manda a própria imagem para o buscador, e ele mostra onde ela já apareceu antes. Foto velha usada como nova é um dos truques mais comuns: a imagem é verdadeira, o **contexto** é falso.",
    "Professional fact-checkers don't read the suspicious page to the end. They do **lateral reading**: open another tab and ask **who is behind** it. A simple method called **SIFT** has four steps:\n"
    "- **Stop**: notice the strong emotion? Breathe before believing or passing it on.\n"
    "- **Investigate the source**: who is this site or profile? What do others say about it?\n"
    "- **Find better coverage**: are well-known outlets and agencies covering it?\n"
    "- **Trace to the original**: where did the photo, the number, the quote come from? What's the original, with date and place?\n"
    "For photos there's **reverse image search**: you send the image itself to the search engine, and it shows where it appeared before. An old photo passed off as new is one of the most common tricks: the image is real, the **context** is false."),
  [termo(L("Leitura lateral", "Lateral reading"), L("Sair da página suspeita e pesquisar em outra aba quem está por trás dela.", "Leaving the suspicious page and searching in another tab for who's behind it.")),
   termo(L("Busca reversa de imagem", "Reverse image search"), L("Pesquisar usando a própria foto, para ver onde ela já apareceu.", "Searching with the photo itself, to see where it appeared before.")),
   termo(L("Contexto", "Context"), L("Onde, quando e por que algo aconteceu; a mesma foto muda de sentido fora dele.", "Where, when and why something happened; the same photo changes meaning outside it."))],
  [ordenar(L("Ponha os passos do SIFT na ordem.", "Put the SIFT steps in order."),
     [L("Parar: perceber a emoção e não repassar ainda", "Stop: notice the emotion and don't pass it on yet"),
      L("Investigar a fonte: quem é esse site?", "Investigate the source: who is this site?"),
      L("Achar cobertura melhor: quem mais confiável fala disso?", "Find better coverage: who more trustworthy covers it?"),
      L("Rastrear a origem: achar a foto ou a frase original, com data", "Trace the origin: find the original photo or quote, with a date")],
     L("Primeiro se para, depois se olha quem fala, depois quem mais fala, e por fim se procura o original. Às vezes o segundo passo já resolve: se o site é conhecido por inventar, nem precisa ir adiante.",
       "First you stop, then look at who's speaking, then who else is, and finally look for the original. Sometimes step two settles it: if the site is known for making things up, you needn't go further."),
     [L("O primeiro passo não é pesquisar nada.", "The first step isn't searching anything."), L("O original vem por último: é o passo mais trabalhoso.", "The original comes last: it's the most work.")]),
   lab(L("Descubra quem publicou a foto da ponte e de onde ela veio de verdade", "Find out who published the bridge photo and where it really came from"),
     "navegador", {
       "motor": "buscai.exemplo", "inicio": "noticias-urgentes-agora.exemplo/ponte-de-igara-cai",
       "paginas": {
         "noticias-urgentes-agora.exemplo/ponte-de-igara-cai": {"titulo": L("PONTE DE IGARÁ CAI DURANTE A MADRUGADA", "IGARÁ BRIDGE FALLS OVERNIGHT"), "marca": L("Notícias Urgentes Agora", "Urgent News Now"),
           "blocos": [{"aviso": L("[foto: ponte de concreto partida ao meio sobre um rio cheio]", "[photo: a concrete bridge split in two over a swollen river]")},
                      {"p": L("Moradores estão desesperados. Compartilhe para avisar a todos!", "Residents are desperate. Share to warn everyone!")},
                      {"botao": {"rot": L("Pesquisar esta imagem no Buscaí Imagens", "Search this image on Buscaí Images"), "url": "imagens.buscai.exemplo/resultado-ponte"}}]},
         "imagens.buscai.exemplo/resultado-ponte": {"titulo": L("Buscaí Imagens: onde esta foto já apareceu", "Buscaí Images: where this photo appeared before"), "marca": L("Buscaí Imagens", "Buscaí Images"),
           "blocos": [{"p": L("A mesma imagem foi encontrada em 14 páginas. A mais antiga:", "The same image was found on 14 pages. The oldest:")},
                      {"link": {"rot": L("Jornal do Ribeira · 12/03/2019 · Enchente derruba ponte em Vale Azul", "Ribeira Journal · 12/03/2019 · Flood brings down bridge in Vale Azul"), "url": "jornaldoribeira.exemplo/2019/enchente-vale-azul"}},
                      {"p": L("Mais recentes: noticias-urgentes-agora.exemplo (hoje), três perfis em redes sociais (hoje).", "Most recent: noticias-urgentes-agora.exemplo (today), three social media profiles (today).")}]},
         "jornaldoribeira.exemplo/2019/enchente-vale-azul": {"titulo": L("Enchente derruba ponte em Vale Azul", "Flood brings down bridge in Vale Azul"), "marca": L("Jornal do Ribeira · 12 de março de 2019", "Ribeira Journal · 12 March 2019"),
           "blocos": [{"p": L("A cheia do rio Turvo derrubou na noite de ontem a ponte da estrada vicinal de Vale Azul, a 300 km de Igará. Ninguém se feriu.", "The Turvo river flood brought down the Vale Azul side-road bridge last night, 300 km from Igará. No one was hurt.")}]},
         "checaai.exemplo/quem-e/noticias-urgentes-agora": {"titulo": L("Quem é o site “Notícias Urgentes Agora”?", "Who is the “Urgent News Now” site?"), "marca": L("Checaí · agência de checagem", "Checaí · fact-checking agency"),
           "blocos": [{"p": L("O site não tem endereço, nem jornalistas identificados. Desde 2024, já publicou 37 notícias que verificamos como falsas, quase todas com fotos antigas e títulos alarmantes. Ganha dinheiro com anúncios.", "The site has no address and no named journalists. Since 2024 it has published 37 stories we verified as false, nearly all with old photos and alarming headlines. It makes money from ads.")}]}},
       "busca": [
         {"quando": ["noticias", "urgentes"], "resultados": [
           {"url": "vpn-turbo-gratis.exemplo", "titulo": L("Navegue sem rastros: VPN grátis", "Browse without a trace: free VPN"), "desc": L("Baixe agora.", "Download now."), "patrocinado": True},
           {"url": "checaai.exemplo/quem-e/noticias-urgentes-agora", "titulo": L("Quem é o site “Notícias Urgentes Agora”? · Checaí", "Who is the “Urgent News Now” site? · Checaí"), "desc": L("Levantamento sobre o site e as notícias que ele já publicou.", "A survey of the site and the stories it has published.")},
           {"url": "noticias-urgentes-agora.exemplo", "titulo": L("Notícias Urgentes Agora", "Urgent News Now"), "desc": L("As notícias que a mídia esconde.", "The news the media hides.")}]},
         {"padrao": True, "resultados": [{"url": "noticias-urgentes-agora.exemplo/ponte-de-igara-cai", "titulo": L("PONTE DE IGARÁ CAI", "IGARÁ BRIDGE FALLS"), "desc": L("Compartilhe!", "Share!")}]}]},
     [meta(L("Fazer a **busca reversa** da foto", "Do a **reverse search** of the photo"), ["visitou", "imagens.buscai.exemplo/resultado-ponte"]),
      meta(L("Abrir a **publicação mais antiga** da foto", "Open the photo's **oldest publication**"), ["visitou", "jornaldoribeira.exemplo/2019/enchente-vale-azul"]),
      meta(L("Pesquisar **quem é o site** que publicou (leitura lateral)", "Search for **who the publishing site is** (lateral reading)"), ["visitou", "checaai.exemplo/quem-e/noticias-urgentes-agora"]),
      meta(L("Não clicar em anúncio", "Don't click an ad"), ["clicouAnuncio"], nao=True, alerta=L("Era um anúncio pago, não uma resposta à pesquisa.", "It was a paid ad, not an answer to the search."))],
     [{"a": "clicar", "url": "imagens.buscai.exemplo/resultado-ponte", "via": "link"}, {"a": "clicar", "url": "jornaldoribeira.exemplo/2019/enchente-vale-azul", "via": "link"},
      {"a": "ir", "url": "noticias urgentes agora"}, {"a": "clicar", "url": "checaai.exemplo/quem-e/noticias-urgentes-agora", "via": "resultado"}],
     L("A busca reversa mostra que a foto é de **março de 2019**, de uma enchente em **Vale Azul**, a 300 km. A imagem é verdadeira; o título é falso. A leitura lateral completa: o site não tem responsáveis e já publicou dezenas de falsas, sempre com foto velha. Pronto: dá para avisar o grupo com prova.",
       "The reverse search shows the photo is from **March 2019**, a flood in **Vale Azul**, 300 km away. The image is real; the headline is false. Lateral reading completes it: the site has no one responsible and has published dozens of false stories, always with old photos. Done: you can warn the group with proof."),
     [L("Use o botão “Pesquisar esta imagem” e abra o resultado mais antigo.", "Use the “Search this image” button and open the oldest result."), L("Depois digite na barra de endereço o nome do site (notícias urgentes agora) para pesquisar quem ele é. Pule o anúncio.", "Then type the site's name (urgent news now) in the address bar to search who it is. Skip the ad.")])],
  escolha(L("Um perfil posta o print de uma “manchete” de jornal conhecido: “Governo vai confiscar a poupança”. Pela leitura lateral, o que fazer?", "A profile posts a screenshot of a well-known newspaper's “headline”: “Government to seize savings”. By lateral reading, what do you do?"),
     [(L("Dar zoom no print para ver se as letras parecem mesmo as do jornal", "Zoom into the screenshot to see if the letters really look like the paper's"), False, L("Print se falsifica fácil; ficar no print é ler na vertical.", "Screenshots are easy to fake; staying on it is reading vertically.")),
      (L("Abrir o site do próprio jornal e procurar se essa manchete existe lá", "Open the newspaper's own site and look for that headline there"), True, L("Isso: você sai do print e vai à fonte.", "Right: you leave the screenshot and go to the source.")),
      (L("Ler os comentários do post para ver se a maioria acredita na manchete", "Read the post's comments to see whether most people believe the headline"), False, L("A opinião da maioria não confirma fato.", "The majority's opinion doesn't confirm a fact."))],
     L("Print não é fonte: é uma imagem que qualquer um edita. A leitura lateral manda sair dali e conferir no lugar original.",
       "A screenshot isn't a source: it's an image anyone can edit. Lateral reading says leave it and check at the original place."),
     [L("Onde a manchete deveria estar, se fosse verdadeira?", "Where would the headline be, if it were true?"), L("Saia do print.", "Leave the screenshot.")]),
  L("Não leia só a página suspeita: abra **outra aba** e pergunte quem está por trás. Foto chocante pede **busca reversa** para achar o original.", "Don't just read the suspicious page: open **another tab** and ask who's behind it. A shocking photo calls for a **reverse search** to find the original."),
  [escolha(L("A busca reversa mostrou que a foto existe desde 2019, em outra cidade. O que isso prova?", "The reverse search showed the photo exists since 2019, in another town. What does that prove?"),
     [(L("Que a foto foi montada num programa de edição", "That the photo was edited together in a program"), False, L("A foto pode ser verdadeira; o que mudou foi o contexto.", "The photo may be real; what changed was the context.")),
      (L("Que a imagem é real, mas está sendo usada fora do contexto", "That the image is real, but is being used out of context"), True, L("Isso: foto velha, título novo.", "Right: old photo, new headline.")),
      (L("Que nada mais pode ser descoberto e a dúvida fica sem resposta", "That nothing more can be found and the doubt stays unanswered"), False, L("Pelo contrário: você achou a origem.", "On the contrary: you found the origin."))],
     L("Foto antiga com título novo: imagem real, contexto falso.", "Old photo with a new headline: real image, false context."),
     [L("A foto existia antes do fato?", "Did the photo exist before the event?"), L("Contexto.", "Context.")])],
  resumo=L("A foto de uma ponte caída corre a cidade, mas a ponte de Igará está de pé.", "A photo of a fallen bridge is going round town, but Igará's bridge is standing.")))

M.append(missao("m11c", 11, L("Antes de compartilhar", "Before you share"), "capybara",
  L("Agora é a Dona Lurdes, da padaria, quem chega animada: “A prefeitura vai dar R$ 500 para quem se cadastrar até sexta! Já mandei para as minhas clientes!”. A Capybara puxou uma cadeira para ela. “Que tal a gente conferir juntas, antes de mais gente se cadastrar?”",
    "Now it's Dona Lurdes, from the bakery, who arrives excited: “City hall is giving R$ 500 to anyone who signs up by Friday! I've already sent it to my customers!”. Capybara pulled up a chair for her. “How about we check together, before more people sign up?”"),
  L("Conferir é mais rápido do que parece. Três atalhos:\n"
    "- **Fonte primária**: vá a quem teria dado a notícia. Benefício da prefeitura estaria no **site oficial** dela; no buscador, `site:gov.br` mostra só páginas cujo endereço **termina** em gov.br.\n"
    "- **Agências de checagem**: equipes que investigam boatos e publicam o resultado, com as provas. Procure o assunto + “checagem”.\n"
    "- **Data**: notícia velha recirculando confunde muito. Confira o dia da publicação.\n"
    "Benefício falso tem um objetivo: levar você a um **site de cadastro** que coleta CPF, dados do banco e às vezes cobra uma “taxa”. Achou que era falso? Avise quem mandou, com o link da checagem, e com gentileza: errar acontece. Se você mesmo repassou, **corrija no mesmo lugar** onde compartilhou.",
    "Checking is faster than it looks. Three shortcuts:\n"
    "- **Primary source**: go to whoever would have given the news. A city benefit would be on its **official site**; in the search engine, `site:gov.br` shows only pages whose address **ends** in gov.br.\n"
    "- **Fact-checking agencies**: teams that investigate rumours and publish the result, with the evidence. Search the topic + “fact check”.\n"
    "- **Date**: old news recirculating causes a lot of confusion. Check the publication date.\n"
    "A fake benefit has one goal: to lead you to a **sign-up site** that collects your CPF, bank details and sometimes charges a “fee”. Think it's false? Tell whoever sent it, with the fact-check link, and kindly: mistakes happen. If you passed it on yourself, **correct it in the same place** you shared it."),
  [termo(L("Fonte primária", "Primary source"), L("Quem tem a informação na origem: o órgão, o documento, a pessoa que disse.", "Whoever has the information at its origin: the agency, the document, the person who said it.")),
   termo(L("Agência de checagem", "Fact-checking agency"), L("Equipe que investiga boatos e publica o que é verdade, com as provas.", "A team that investigates rumours and publishes what's true, with evidence.")),
   termo(L("site:", "site:"), L("Comando do buscador que mostra só páginas de um domínio, como site:gov.br.", "A search command that shows only pages from one domain, like site:gov.br."))],
  [multipla(L("Quais destes ajudam a conferir o “auxílio de R$ 500” da prefeitura?", "Which of these help check city hall's “R$ 500 benefit”?"),
     [(L("Procurar o aviso no site oficial da prefeitura", "Look for the notice on city hall's official site"), True),
      (L("Pesquisar o assunto numa agência de checagem", "Search the topic at a fact-checking agency"), True),
      (L("Olhar a data em que a notícia foi publicada", "Look at the date the news was published"), True),
      (L("Fazer o cadastro no link “só para ver se funciona”", "Sign up at the link “just to see if it works”"), False),
      (L("Contar quantas amigas já receberam a mesma mensagem", "Count how many friends have got the same message"), False)],
     L("Site oficial, agência de checagem e data são verificações de verdade. Fazer o cadastro “para ver” já entrega seus dados, e muita gente recebendo a mesma corrente não prova nada.",
       "Official site, fact-checking agency and date are real checks. Signing up “to see” already hands over your data, and lots of people getting the same chain message proves nothing."),
     [L("Quais opções levam a uma fonte que dá para conferir?", "Which options lead to a source you can check?"), L("Fazer o cadastro já é cair.", "Signing up is already falling for it.")]),
   lab(L("Confira o auxílio de R$ 500 antes de mais gente se cadastrar", "Check the R$ 500 benefit before more people sign up"),
     "navegador", {
       "motor": "buscai.exemplo", "inicio": "buscai.exemplo",
       "paginas": {
         "igara.gov.br/noticias/auxilio-500-e-falso": {"titulo": L("Alerta: “auxílio de R$ 500” é golpe", "Alert: the “R$ 500 benefit” is a scam"), "marca": L("Prefeitura de Igará · Notícias", "Igará City Hall · News"),
           "blocos": [{"p": L("A Prefeitura de Igará não criou nenhum auxílio de R$ 500. Mensagens com link de cadastro são falsas. Benefícios municipais são anunciados só neste site e atendidos pelo 156.", "Igará City Hall has created no R$ 500 benefit. Messages with a sign-up link are false. City benefits are announced only on this site and handled by 156.")}]},
         "checaai.exemplo/auxilio-500-igara": {"titulo": L("É falso que a Prefeitura de Igará vai pagar R$ 500 a quem se cadastrar", "False: Igará City Hall is not paying R$ 500 to anyone who signs up"), "marca": L("Checaí · agência de checagem", "Checaí · fact-checking agency"),
           "blocos": [{"p": L("Checado em 22/12. O link da corrente leva a um site registrado há 4 dias, que pede CPF, dados bancários e uma “taxa de liberação” de R$ 19,90.", "Checked on 22/12. The chain message's link leads to a site registered 4 days ago, asking for CPF, bank details and an R$ 19.90 “release fee”.")}]},
         "cadastro-auxilio500.exemplo": {"titulo": L("Cadastre-se e receba R$ 500", "Sign up and get R$ 500"), "marca": L("Auxílio Igará 500", "Igará Benefit 500"),
           "blocos": [{"p": L("Informe CPF, banco, agência, conta e pague R$ 19,90 de taxa.", "Enter CPF, bank, branch, account and pay an R$ 19.90 fee.")}]}},
       "busca": [
         {"quando": ["auxil", "500"], "site": "gov.br", "resultados": [
           {"url": "igara.gov.br/noticias/auxilio-500-e-falso", "titulo": L("Alerta: “auxílio de R$ 500” é golpe · Prefeitura de Igará", "Alert: the “R$ 500 benefit” is a scam · Igará City Hall"), "desc": L("A prefeitura não criou nenhum auxílio de R$ 500.", "City hall has created no R$ 500 benefit.")}]},
         {"quando": ["auxil", "500"], "resultados": [
           {"url": "cadastro-auxilio500.exemplo", "titulo": L("Auxílio de R$ 500: cadastre-se até sexta", "R$ 500 benefit: sign up by Friday"), "desc": L("Garanta o seu.", "Get yours."), "patrocinado": True},
           {"url": "checaai.exemplo/auxilio-500-igara", "titulo": L("É falso que a Prefeitura de Igará vai pagar R$ 500 · Checaí", "False: Igará City Hall is not paying R$ 500 · Checaí"), "desc": L("Checagem com as provas.", "A fact-check with evidence.")},
           {"url": "igara.gov.br.auxilio500.exemplo", "titulo": L("Auxílio Igará 500 · site oficial", "Igará Benefit 500 · official site"), "desc": L("Cadastro rápido.", "Quick sign-up.")}]}]},
     [meta(L("Pesquisar com **site:gov.br**, para ver só páginas do governo", "Search with **site:gov.br**, to see only government pages"), ["buscou", {"site": "gov.br"}]),
      meta(L("Ler o aviso no **site oficial** da prefeitura", "Read the notice on city hall's **official site**"), ["visitou", "igara.gov.br/noticias/auxilio-500-e-falso"]),
      meta(L("Ler a **checagem** da agência", "Read the agency's **fact-check**"), ["visitou", "checaai.exemplo/auxilio-500-igara"]),
      meta(L("Não entrar em site de cadastro falso", "Don't go into a fake sign-up site"), ["visitou", "cadastro-auxilio500.exemplo*"], nao=True, alerta=L("Esse era o site que coleta CPF e dados do banco.", "That was the site collecting CPF and bank details.")),
      meta(L("Não entrar no endereço que só começa com igara.gov.br", "Don't go into the address that only starts with igara.gov.br"), ["visitou", "igara.gov.br.auxilio500.exemplo*"], nao=True, alerta=L("Esse endereço termina em auxilio500.exemplo: o “igara.gov.br” do começo é disfarce.", "That address ends in auxilio500.exemplo: the “igara.gov.br” at the start is a disguise."))],
     [{"a": "buscar", "termo": "auxílio 500 igará site:gov.br"}, {"a": "clicar", "url": "igara.gov.br/noticias/auxilio-500-e-falso", "via": "resultado"},
      {"a": "buscar", "termo": "auxílio 500 igará checagem"}, {"a": "clicar", "url": "checaai.exemplo/auxilio-500-igara", "via": "resultado"}],
     L("Com `site:gov.br`, o buscador mostra só endereços que terminam em gov.br, e o golpe “igara.gov.br.auxilio500.exemplo” some, porque termina em auxilio500.exemplo. O site da prefeitura diz que não existe auxílio, e a agência mostra a prova: site criado há 4 dias, cobrando taxa. Agora a Dona Lurdes pode avisar as clientes com o link da checagem.",
       "With `site:gov.br`, the search engine shows only addresses ending in gov.br, and the scam “igara.gov.br.auxilio500.exemplo” disappears, because it ends in auxilio500.exemplo. City hall's site says there's no benefit, and the agency shows the evidence: a site created 4 days ago, charging a fee. Now Dona Lurdes can warn her customers with the fact-check link."),
     [L("Pesquise “auxílio 500 igará site:gov.br” e abra o resultado da prefeitura.", "Search “auxílio 500 igará site:gov.br” and open city hall's result."), L("Depois pesquise de novo sem o site: e abra a Checaí. Fuja do anúncio e de endereços que não terminam em gov.br.", "Then search again without site: and open Checaí. Avoid the ad and addresses that don't end in gov.br.")])],
  escolha(L("Você repassou ontem uma notícia no grupo da igreja e hoje descobriu que era falsa. O que fazer?", "Yesterday you passed on a story in the church group and today found out it was false. What do you do?"),
     [(L("Apagar a mensagem em silêncio, para ninguém perceber o engano", "Quietly delete the message, so nobody notices the mistake"), False, L("Quem já leu continua acreditando.", "Whoever already read it keeps believing it.")),
      (L("Avisar no mesmo grupo que era falsa, com o link da checagem", "Say in the same group that it was false, with the fact-check link"), True, L("Isso: a correção chega a quem recebeu o erro.", "Right: the correction reaches whoever got the error.")),
      (L("Esperar alguém perguntar e só então explicar em conversa particular", "Wait for someone to ask and only then explain in private"), False, L("A maioria nunca vai perguntar.", "Most people will never ask."))],
     L("Corrigir no mesmo lugar onde se compartilhou é o que desfaz o estrago. Errar e corrigir é sinal de responsabilidade, não de vergonha.",
       "Correcting in the same place you shared is what undoes the damage. Getting it wrong and correcting it is a sign of responsibility, not shame."),
     [L("Quem recebeu a notícia falsa?", "Who received the false story?"), L("A correção tem que chegar às mesmas pessoas.", "The correction has to reach the same people.")]),
  L("Antes de repassar: **fonte primária** (o site oficial), **checagem** e **data**. Repassou errado? **Corrija no mesmo lugar**.", "Before passing it on: **primary source** (the official site), **fact-check** and **date**. Shared something wrong? **Correct it in the same place**."),
  [escolha(L("Por que pesquisar com site:gov.br ajuda a conferir um benefício do governo?", "Why does searching with site:gov.br help check a government benefit?"),
     [(L("Porque mostra só páginas cujo endereço termina em gov.br", "Because it shows only pages whose address ends in gov.br"), True, L("Isso: e tira os disfarces que só começam com o nome oficial.", "Right: and it removes disguises that only start with the official name.")),
      (L("Porque o governo paga o buscador para aparecer em primeiro lugar sempre", "Because the government pays the search engine to always appear first"), False, L("Não é anúncio: é um filtro por domínio.", "It isn't an ad: it's a domain filter.")),
      (L("Porque bloqueia todos os anúncios e vírus do computador enquanto você pesquisa", "Because it blocks every ad and virus on the computer while you search"), False, L("Ele só filtra os resultados pelo endereço.", "It only filters results by address."))],
     L("site:gov.br filtra pelo final do domínio.", "site:gov.br filters by the end of the domain."),
     [L("O que o comando olha no endereço?", "What does the command look at in the address?"), L("O final.", "The ending.")])],
  resumo=L("A Dona Lurdes já repassou que a prefeitura vai dar R$ 500 a quem se cadastrar.", "Dona Lurdes has already passed on that city hall is giving R$ 500 to anyone who signs up.")))

# ======================= Mundo 12 · AI =======================
def pecas_iptu():
    return [
        {"id": "tarefa", "tipo": L("tarefa", "task"), "t": L("Quando vence a primeira parcela do IPTU 2027 de Igará e quanto é o desconto à vista?", "When is the first instalment of Igará's 2027 property tax due, and what's the discount for paying in full?")},
        {"id": "contexto", "tipo": L("contexto", "context"), "t": L("Moro em Igará e costumo pagar em parcelas.", "I live in Igará and usually pay in instalments.")}]

M.append(missao("m12a", 12, L("O que é um assistente de IA", "What an AI assistant is"), "capybara",
  L("A neta deu ao Seu Tonho um aplicativo de inteligência artificial: “é só perguntar, vô”. Ele perguntou quando vence o IPTU e recebeu uma resposta bonita, cheia de certeza. A Capybara leu junto e sorriu: “Bem escrita, é. Agora vamos ver se está certa.”",
    "His granddaughter gave Seu Tonho an artificial intelligence app: “just ask, grandpa”. He asked when the property tax is due and got a nice answer, full of certainty. Capybara read along and smiled: “Well written, yes. Now let's see if it's right.”"),
  L("Um assistente de IA (um “chatbot”) aprendeu com uma quantidade enorme de textos a **prever a próxima palavra**. Por isso escreve muito bem e responde quase tudo. Mas ele não “sabe” as coisas como uma pessoa sabe:\n"
    "- Ele pode **errar com toda a confiança**: inventar uma data, um número, até uma lei. Isso tem nome: **alucinação**.\n"
    "- Ele pode estar **desatualizado**: aprendeu até certa data.\n"
    "- Muitos já **pesquisam na internet** e mostram links. Ajuda, mas não resolve: ele ainda pode resumir errado ou citar uma fonte que não diz aquilo. **Abra a fonte.**\n"
    "Ótimo para: escrever um rascunho, explicar com outras palavras, dar ideias, resumir um texto que você mesmo colou. Perigoso para: datas, valores, regras, saúde, dinheiro e direitos, sem conferir. A responsabilidade pelo que você faz com a resposta é sua.",
    "An AI assistant (a “chatbot”) learned from a huge amount of text to **predict the next word**. That's why it writes very well and answers almost anything. But it doesn't “know” things the way a person does:\n"
    "- It can **be wrong with complete confidence**: invent a date, a number, even a law. That has a name: **hallucination**.\n"
    "- It can be **out of date**: it learned up to a certain date.\n"
    "- Many now **search the internet** and show links. That helps, but doesn't settle it: it can still summarise wrongly or cite a source that doesn't say that. **Open the source.**\n"
    "Great for: writing a draft, explaining in other words, giving ideas, summarising a text you pasted yourself. Risky for: dates, amounts, rules, health, money and rights, unchecked. Responsibility for what you do with the answer is yours."),
  [termo(L("Assistente de IA", "AI assistant"), L("Programa que conversa por texto ou voz e escreve respostas prevendo palavras.", "A program that chats by text or voice and writes answers by predicting words.")),
   termo(L("Alucinação", "Hallucination"), L("Quando a IA inventa uma informação e a apresenta como se fosse verdade.", "When AI invents information and presents it as true.")),
   termo(L("Conferir na fonte", "Check the source"), L("Abrir o documento ou site original e ver se ele diz mesmo o que a resposta afirma.", "Opening the original document or site and seeing whether it really says what the answer claims."))],
  [classificar(L("Para cada uso, o assistente de IA é uma boa ajuda ou precisa de conferência séria?", "For each use, is the AI assistant good help or does it need serious checking?"),
     [("bom", L("Boa ajuda (é só revisar)", "Good help (just review it)")), ("conferir", L("Só com conferência na fonte", "Only with source checking"))],
     [(L("Escrever um rascunho de convite para o aniversário da neta", "Write a draft invitation for the granddaughter's birthday"), "bom"),
      (L("Dizer a dose de um remédio para pressão", "Say the dose of a blood pressure medicine"), "conferir"),
      (L("Explicar com palavras simples um texto que você colou", "Explain in simple words a text you pasted"), "bom"),
      (L("Informar o prazo para pedir um benefício do governo", "Give the deadline to apply for a government benefit"), "conferir"),
      (L("Dar ideias de receitas com mandioca", "Suggest cassava recipes"), "bom")],
     L("Onde errar custa pouco e você revisa o resultado (convite, ideias, explicação de um texto seu), a IA ajuda muito. Onde há número, prazo, saúde ou direito, uma alucinação custa caro: confira na fonte oficial ou com quem é responsável.",
       "Where mistakes cost little and you review the result (invitation, ideas, explaining your own text), AI helps a lot. Where there are numbers, deadlines, health or rights, a hallucination is costly: check the official source or with whoever is responsible."),
     [L("Se a resposta vier errada, o que acontece?", "If the answer comes out wrong, what happens?"), L("Dose e prazo podem prejudicar você.", "A dose and a deadline can harm you.")]),
   lab(L("Pergunte sobre o IPTU e confira cada afirmação na fonte", "Ask about the property tax and check each claim against the source"),
     "assistente", {
       "pecas": pecas_iptu(),
       "respostas": [
         {"id": "geral", "quando": {"tem": []}, "partes": [{"t": L("Posso ajudar! Mas o que você quer saber?", "Happy to help! But what do you want to know?")}]},
         {"id": "iptu", "quando": {"tem": ["tarefa"]}, "partes": [
           {"t": L("Claro! Aqui está o que encontrei sobre o IPTU 2027 de Igará:", "Sure! Here's what I found about Igará's 2027 property tax:")},
           {"t": L("A primeira parcela vence em 10 de fevereiro de 2027.", "The first instalment is due on 10 February 2027."), "af": "data", "falsa": True,
            "fonte": L("igara.gov.br/iptu: “Primeira parcela: 15 de março de 2027.”", "igara.gov.br/iptu: “First instalment: 15 March 2027.”")},
           {"t": L("Dá para pagar por boleto ou Pix, pelo site oficial da prefeitura.", "You can pay by bill slip or Pix, on city hall's official site."), "af": "pagar",
            "fonte": L("igara.gov.br/iptu: “Pagamento por boleto ou Pix, emitidos neste site.”", "igara.gov.br/iptu: “Payment by bill slip or Pix, issued on this site.”")},
           {"t": L("Quem paga à vista ganha 10% de desconto.", "Paying in full gets a 10% discount."), "af": "desconto", "falsa": True,
            "fonte": L("igara.gov.br/iptu: “Cota única com 5% de desconto até 15 de março.”", "igara.gov.br/iptu: “Single payment with a 5% discount until 15 March.”")}]}]},
     [meta(L("Fazer a pergunta ao assistente", "Ask the assistant the question"), ["resposta", "iptu"]),
      meta(L("Abrir a fonte de **cada** afirmação e dizer se a resposta acertou ou errou", "Open the source of **each** claim and say whether the answer was right or wrong"), ["julgouTudo"])],
     [{"a": "peca", "id": "tarefa", "v": True}, {"a": "peca", "id": "contexto", "v": True}, {"a": "perguntar"},
      {"a": "fonte", "af": "data"}, {"a": "julgar", "af": "data", "v": "errada"},
      {"a": "fonte", "af": "pagar"}, {"a": "julgar", "af": "pagar", "v": "certa"},
      {"a": "fonte", "af": "desconto"}, {"a": "julgar", "af": "desconto", "v": "errada"}],
     L("De três afirmações ditas com a mesma segurança, duas estavam erradas: a data (é 15 de março) e o desconto (é 5%). A forma de pagar estava certa. Não dá para saber qual é qual só pelo jeito que a IA escreve: só abrindo a fonte.",
       "Of three claims stated with the same confidence, two were wrong: the date (it's 15 March) and the discount (it's 5%). The payment method was right. You can't tell which is which from how the AI writes: only by opening the source."),
     [L("Marque a pergunta (e o contexto, se quiser) e envie o pedido.", "Tick the question (and the context, if you like) and send the request."), L("Em cada afirmação, toque em “Conferir na fonte”, leia e diga se acertou ou errou. Compare número por número.", "On each claim, tap “Check the source”, read it and say whether it was right or wrong. Compare number by number.")])],
  escolha(L("O assistente respondeu com um link para o site do INSS. Qual é a atitude certa?", "The assistant answered with a link to the social security site. What's the right attitude?"),
     [(L("Confiar, porque com link a resposta já foi checada pelo próprio assistente", "Trust it, because with a link the answer has already been checked by the assistant"), False, L("O link pode não dizer o que o resumo diz.", "The link may not say what the summary says.")),
      (L("Abrir o link e ver se a página diz mesmo aquilo, com o mesmo número", "Open the link and see whether the page really says that, with the same number"), True, L("Isso: link ajuda, mas só vale se você ler.", "Right: a link helps, but only counts if you read it.")),
      (L("Desconfiar de tudo e nunca mais usar IA para nada, nem para rascunho", "Distrust everything and never use AI again, not even for drafts"), False, L("Para rascunho e ideias ela ajuda muito; o cuidado é com fatos.", "For drafts and ideas it helps a lot; the care is with facts."))],
     L("Assistente com busca na internet ainda pode resumir errado ou apontar uma página que não diz aquilo. O link é um atalho para conferir, não a conferência.",
       "An assistant with internet search can still summarise wrongly or point to a page that doesn't say that. The link is a shortcut to checking, not the check itself."),
     [L("Quem leu a página: você ou só o assistente?", "Who read the page: you or only the assistant?"), L("Abra a fonte.", "Open the source.")]),
  L("A IA **prevê palavras**: escreve bem e pode **errar com confiança**. Datas, valores, saúde e direitos: **abra a fonte** antes de agir.", "AI **predicts words**: it writes well and can **be wrong with confidence**. Dates, amounts, health and rights: **open the source** before acting."),
  [escolha(L("Por que um assistente de IA às vezes inventa informações?", "Why does an AI assistant sometimes invent information?"),
     [(L("Porque foi programado para enganar quem não entende de tecnologia", "Because it was programmed to deceive people who don't understand technology"), False, L("Não é de propósito: é o jeito como ele funciona.", "It isn't on purpose: it's how it works.")),
      (L("Porque escreve prevendo palavras prováveis, mesmo sem ter o fato certo", "Because it writes by predicting likely words, even without the right fact"), True, L("Isso: soa certo sem ser certo.", "Right: it sounds right without being right.")),
      (L("Porque a internet do celular estava fraca na hora da pergunta", "Because the phone's internet was weak at the time of the question"), False, L("Conexão fraca não faz a IA inventar.", "A weak connection doesn't make AI invent."))],
     L("A IA prevê o texto mais provável; quando não tem o dado, ainda assim escreve algo que parece certo.", "AI predicts the most likely text; when it lacks the data, it still writes something that seems right."),
     [L("O que a IA faz para escrever?", "What does AI do to write?"), L("Prevê palavras.", "Predicts words.")])],
  resumo=L("O assistente do Seu Tonho respondeu sobre o IPTU com muita certeza.", "Seu Tonho's assistant answered about the property tax with great certainty.")))

M.append(missao("m12b", 12, L("Pedir bem", "Asking well"), "jaci",
  L("A associação de moradores precisa avisar sobre a reunião da reforma da praça, e a Jaci quer que o Seu Tonho escreva o aviso com a ajuda da IA. Ele digitou “faz um texto aí” e recebeu três parágrafos que não diziam nem o dia. “O problema não foi a máquina”, disse a Jaci. “Foi o pedido.”",
    "The residents' association needs to announce the meeting about the square's renovation, and Jaci wants Seu Tonho to write the notice with AI's help. He typed “write a text” and got three paragraphs that didn't even give the day. “The problem wasn't the machine,” said Jaci. “It was the request.”"),
  L("A IA não lê pensamento: ela trabalha com o que você escreve. Um bom pedido costuma ter quatro peças:\n"
    "- **Tarefa**: o que você quer (um aviso, um resumo, uma lista).\n"
    "- **Contexto**: os fatos que ela não tem como saber (dia, hora, lugar, assunto).\n"
    "- **Formato**: tamanho e jeito (até 5 linhas, em tópicos, com a data em destaque).\n"
    "- **Público**: para quem é (vizinhos idosos, criança, uma empresa), o que muda as palavras.\n"
    "Depois, **revise**: confira se os fatos que você deu voltaram iguais (a IA às vezes troca um número) e peça ajustes (“mais curto”, “tire a gíria”). Refazer o pedido é normal: é assim que se usa. E nunca coloque no pedido o que não diria a um desconhecido: CPF, senha, dados de saúde, documentos de outras pessoas.",
    "AI doesn't read minds: it works with what you write. A good request usually has four pieces:\n"
    "- **Task**: what you want (a notice, a summary, a list).\n"
    "- **Context**: facts it can't know (day, time, place, topic).\n"
    "- **Format**: length and style (up to 5 lines, as bullet points, with the date highlighted).\n"
    "- **Audience**: who it's for (elderly neighbours, a child, a company), which changes the words.\n"
    "Then **review**: check the facts you gave came back the same (AI sometimes swaps a number) and ask for tweaks (“shorter”, “drop the slang”). Redoing the request is normal: that's how it's used. And never put in the request what you wouldn't tell a stranger: CPF, password, health data, other people's documents."),
  [termo(L("Pedido (prompt)", "Request (prompt)"), L("O texto que você escreve para a IA: quanto mais claro, melhor a resposta.", "The text you write to the AI: the clearer, the better the answer.")),
   termo(L("Contexto", "Context"), L("Os fatos que só você sabe e que a IA precisa para acertar.", "The facts only you know and that the AI needs to get it right.")),
   termo(L("Refinar", "Refine"), L("Pedir ajustes depois da primeira resposta: mais curto, mais simples, outro tom.", "Asking for tweaks after the first answer: shorter, simpler, another tone."))],
  [classificar(L("Que peça do pedido é cada trecho?", "Which piece of the request is each passage?"),
     [("tarefa", L("Tarefa", "Task")), ("contexto", L("Contexto", "Context")), ("formato", L("Formato", "Format")), ("publico", L("Público", "Audience"))],
     [(L("“Escreva um aviso para o grupo de mensagens”", "“Write a notice for the message group”"), "tarefa"),
      (L("“A reunião é sábado, às 9h, no salão da igreja”", "“The meeting is Saturday, 9 a.m., in the church hall”"), "contexto"),
      (L("“Em no máximo 5 linhas, com a data no começo”", "“In at most 5 lines, with the date at the start”"), "formato"),
      (L("“Para vizinhos mais velhos, com palavras simples”", "“For older neighbours, in simple words”"), "publico")],
     L("Tarefa diz **o que fazer**; contexto traz **os fatos**; formato define **tamanho e jeito**; público diz **para quem**. Faltando o contexto, a IA inventa ou deixa vago, como no “faz um texto aí”.",
       "Task says **what to do**; context brings **the facts**; format sets **length and style**; audience says **for whom**. Without context, the AI makes things up or stays vague, as with “write a text”."),
     [L("Qual trecho traz dia, hora e lugar?", "Which passage brings day, time and place?"), L("“Palavras simples” fala de quem vai ler.", "“Simple words” is about who will read it.")]),
   lab(L("Monte um pedido completo para o aviso da reunião e revise a resposta", "Build a complete request for the meeting notice and review the answer"),
     "assistente", {
       "pecas": [
         {"id": "vago", "tipo": L("pedido vago", "vague request"), "t": L("Faz um texto aí.", "Write a text.")},
         {"id": "tarefa", "tipo": L("tarefa", "task"), "t": L("Escreva um aviso para o grupo de mensagens da associação de moradores.", "Write a notice for the residents' association message group.")},
         {"id": "contexto", "tipo": L("contexto", "context"), "t": L("A reunião é no sábado, às 9h, no salão da igreja, sobre a reforma da praça.", "The meeting is on Saturday, at 9 a.m., in the church hall, about the square's renovation.")},
         {"id": "formato", "tipo": L("formato", "format"), "t": L("Em no máximo 5 linhas, com o dia e a hora logo no começo.", "In at most 5 lines, with the day and time right at the start.")},
         {"id": "publico", "tipo": L("público", "audience"), "t": L("Para vizinhos mais velhos, com palavras simples.", "For older neighbours, in simple words.")}],
       "respostas": [
         {"id": "geral", "quando": {"tem": []}, "partes": [{"t": L("Entendi a informação. O que você quer que eu faça com ela?", "Got the information. What do you want me to do with it?")}]},
         {"id": "vago", "quando": {"tem": ["vago"], "nao": ["tarefa"]}, "partes": [{"t": L("Claro! A comunidade é muito importante e todos devem participar das decisões que afetam o bairro. Juntos somos mais fortes… (três parágrafos sem dia, hora nem lugar)", "Sure! Community is very important and everyone should take part in the decisions affecting the neighbourhood. Together we're stronger… (three paragraphs with no day, time or place)")}]},
         {"id": "curto", "quando": {"tem": ["tarefa"]}, "partes": [{"t": L("Atenção, moradores! Teremos uma reunião importante em breve. Contamos com a presença de todos! (Sem dia, hora nem lugar: faltou contexto.)", "Attention, residents! We'll have an important meeting soon. We count on everyone being there! (No day, time or place: context was missing.)")}]},
         {"id": "completo", "quando": {"tem": ["tarefa", "contexto", "formato", "publico"], "nao": ["vago"]}, "partes": [
           {"t": L("Aqui está o aviso:", "Here's the notice:")},
           {"t": L("SÁBADO, ÀS 10H: reunião da associação no salão da igreja.", "SATURDAY, 10 A.M.: association meeting in the church hall."), "af": "hora", "falsa": True,
            "fonte": L("O seu próprio pedido: “sábado, às 9h”.", "Your own request: “Saturday, at 9 a.m.”.")},
           {"t": L("Vamos conversar sobre a reforma da praça. Sua opinião conta! Traga um vizinho.", "We'll talk about the square's renovation. Your opinion counts! Bring a neighbour."), "af": "assunto",
            "fonte": L("O seu próprio pedido: “sobre a reforma da praça”.", "Your own request: “about the square's renovation”.")}]}]},
     [meta(L("Pedir com **tarefa, contexto, formato e público**, sem o pedido vago", "Ask with **task, context, format and audience**, without the vague request"), ["pediuCom", ["tarefa", "contexto", "formato", "publico"], ["vago"]]),
      meta(L("Receber o aviso completo", "Get the complete notice"), ["resposta", "completo"]),
      meta(L("Conferir cada fato do aviso com o que você pediu", "Check each fact in the notice against what you asked for"), ["julgouTudo"])],
     [{"a": "peca", "id": "tarefa", "v": True}, {"a": "peca", "id": "contexto", "v": True}, {"a": "peca", "id": "formato", "v": True}, {"a": "peca", "id": "publico", "v": True},
      {"a": "perguntar"}, {"a": "fonte", "af": "hora"}, {"a": "julgar", "af": "hora", "v": "errada"}, {"a": "fonte", "af": "assunto"}, {"a": "julgar", "af": "assunto", "v": "certa"}],
     L("Com as quatro peças, o aviso sai curto, simples e com os fatos. Mesmo assim, a IA trocou **9h por 10h**: um erro pequeno que faria metade da vizinhança chegar atrasada. Revisar com o seu pedido do lado pega isso. Na vida real, você pediria: “corrija a hora para 9h”.",
       "With all four pieces, the notice comes out short, simple and factual. Even so, the AI swapped **9 a.m. for 10 a.m.**: a small slip that would make half the neighbourhood arrive late. Reviewing with your request alongside catches it. In real life you'd ask: “fix the time to 9 a.m.”."),
     [L("Desmarque o pedido vago e marque as outras quatro peças. Depois envie.", "Untick the vague request and tick the other four pieces. Then send."), L("Compare a hora e o assunto do aviso com o que você escreveu no pedido.", "Compare the notice's time and topic with what you wrote in the request.")])],
  escolha(L("A Dona Lurdes quer que a IA escreva uma reclamação para a companhia de luz. Qual pedido vai funcionar melhor?", "Dona Lurdes wants AI to write a complaint to the power company. Which request will work best?"),
     [(L("“Escreva uma reclamação bem brava contra a companhia de luz, que é muito ruim”", "“Write a really angry complaint against the power company, which is very bad”"), False, L("Sem fatos, sai um texto bravo e vago.", "Without facts, you get an angry, vague text.")),
      (L("“Reclamação formal: a conta de novembro veio R$ 480, o dobro do normal; peço revisão”", "“Formal complaint: November's bill was R$ 480, double the usual; please review it”"), True, L("Isso: tarefa, fato e o que ela quer, num tom adequado.", "Right: task, fact and what she wants, in a suitable tone.")),
      (L("“Escreva uma carta com o nome completo, o CPF e a senha da conta online da Dona Lurdes”", "“Write a letter with Dona Lurdes's full name, CPF and online account password”"), False, L("Senha e CPF nunca vão num pedido para a IA.", "Password and CPF never go in a request to AI."))],
     L("Pedido bom tem tarefa, fatos e o objetivo. E dado sensível fica de fora: a empresa pede o CPF depois, no canal oficial dela.",
       "A good request has a task, facts and the goal. And sensitive data stays out: the company asks for the CPF later, in its own official channel."),
     [L("Qual pedido traz um fato concreto?", "Which request brings a concrete fact?"), L("Senha nunca.", "Never the password.")]),
  L("Pedido bom = **tarefa + contexto + formato + público**. Depois **revise** os fatos e peça ajustes. Dado sensível **não entra**.", "A good request = **task + context + format + audience**. Then **review** the facts and ask for tweaks. Sensitive data **stays out**."),
  [escolha(L("A IA devolveu um texto bom, mas comprido demais. O que fazer?", "The AI gave back a good text, but far too long. What do you do?"),
     [(L("Começar tudo de novo em outro aplicativo, porque esse não serve", "Start over in another app, because this one's no good"), False, L("Não precisa: é só pedir o ajuste.", "No need: just ask for the tweak.")),
      (L("Pedir em seguida: “deixe em até 5 linhas, mantendo a data e o lugar”", "Ask next: “make it at most 5 lines, keeping the date and place”"), True, L("Isso: refinar é o jeito normal de usar.", "Right: refining is the normal way to use it.")),
      (L("Apagar no olho metade das frases, sem reler, e mandar assim mesmo", "Delete half the sentences by eye, without rereading, and send it anyway"), False, L("Pode sumir justamente a informação importante.", "The important information may be exactly what disappears."))],
     L("Refinar é parte do uso: peça o ajuste e diga o que precisa ficar.", "Refining is part of using it: ask for the tweak and say what must stay."),
     [L("A IA aceita pedidos de ajuste?", "Does the AI accept tweak requests?"), L("Peça mais curto.", "Ask for shorter.")])],
  resumo=L("O Seu Tonho pediu “faz um texto aí” e o aviso da reunião saiu sem o dia.", "Seu Tonho asked “write a text” and the meeting notice came out without the day.")))

M.append(missao("m12c", 12, L("Conferir e proteger", "Check and protect"), "jaci",
  L("Último desafio da jornada. A Dona Lurdes quer pedir a tarifa social de água e pediu ajuda à IA. Antes de enviar, ia colar o CPF e a conta de luz inteira no pedido. E, na mesma semana, uma vizinha recebeu um áudio com a voz do neto pedindo Pix. A Jaci juntou as duas histórias: “A IA ajuda muito. Também ajuda o golpista. Hoje você mostra que sabe usar, conferir e se proteger.”",
    "The journey's last challenge. Dona Lurdes wants to apply for the social water tariff and asked AI for help. Before sending, she was about to paste her CPF and the whole power bill into the request. And, the same week, a neighbour got an audio message in her grandson's voice asking for a Pix. Jaci put the two stories together: “AI helps a lot. It helps scammers too. Today you show you know how to use, check and protect yourself.”"),
  L("Três cuidados fecham a jornada:\n"
    "- **Proteja seus dados**: o que você escreve para a IA fica guardado na empresa por um tempo, e muitas usam as conversas para treinar o sistema (às vezes com pessoas revisando trechos), a não ser que você desligue isso nos ajustes. Nada de CPF, senha, número de cartão, exames, documento de outra pessoa. Para pedir ajuda, descreva o caso sem os números (“tenho renda de um salário mínimo”).\n"
    "- **Confira tudo que vira ação**: a IA pode citar uma lei que não existe, um valor errado, um site que não diz aquilo. Se você vai pedir, pagar ou decidir alguma coisa, abra a fonte oficial.\n"
    "- **Desconfie de voz e vídeo**: hoje se **clona a voz** de alguém com poucos segundos de áudio de rede social, e se faz vídeo falso (**deepfake**). Pedido de dinheiro com pressa, mesmo na voz de quem você ama, se confirma **ligando de volta** para o número salvo. Combine com a família uma **palavra-código**: quem pede ajuda de verdade sabe a palavra.",
    "Three cautions close the journey:\n"
    "- **Protect your data**: what you write to AI is kept by the company for a while, and many use conversations to train the system (sometimes with people reviewing excerpts), unless you switch that off in settings. No CPF, password, card number, test results, someone else's document. To ask for help, describe the case without the numbers (“my income is one minimum wage”).\n"
    "- **Check everything that becomes action**: AI can cite a law that doesn't exist, a wrong amount, a site that doesn't say that. If you're going to apply, pay or decide something, open the official source.\n"
    "- **Distrust voice and video**: today someone's **voice can be cloned** from a few seconds of social media audio, and fake videos made (**deepfake**). An urgent money request, even in a loved one's voice, is confirmed by **calling back** the saved number. Agree a **code word** with your family: whoever really asks for help knows the word."),
  [termo(L("Voz clonada", "Cloned voice"), L("Áudio falso que imita a voz de alguém, feito com IA a partir de gravações curtas.", "Fake audio imitating someone's voice, made with AI from short recordings.")),
   termo(L("Deepfake", "Deepfake"), L("Vídeo ou foto falsos feitos com IA, que mostram alguém fazendo ou dizendo o que nunca fez.", "A fake video or photo made with AI, showing someone doing or saying what they never did.")),
   termo(L("Palavra-código", "Code word"), L("Palavra combinada com a família para confirmar que um pedido urgente é de verdade.", "A word agreed with family to confirm an urgent request is real."))],
  [multipla(L("A vizinha recebeu um áudio na voz do neto: “Vó, bati o carro, manda R$ 2.000 agora, não conta pra mãe”. O que ela deve fazer?", "The neighbour got audio in her grandson's voice: “Grandma, I crashed the car, send R$ 2,000 now, don't tell mum”. What should she do?"),
     [(L("Ligar de volta para o número do neto que já está salvo", "Call back the grandson's number already saved"), True),
      (L("Perguntar a palavra-código combinada com a família", "Ask for the code word agreed with the family"), True),
      (L("Avisar outra pessoa da família, mesmo com o “não conta pra mãe”", "Tell another family member, despite the “don't tell mum”"), True),
      (L("Mandar o Pix logo, porque a voz é igualzinha à dele", "Send the Pix right away, because the voice is exactly his"), False),
      (L("Responder com um áudio dela contando o nome do banco e o saldo", "Reply with an audio of her own giving the bank's name and balance"), False)],
     L("Voz igual não prova mais nada: dá para clonar. Ligar para o número salvo, a palavra-código e falar com outro parente quebram o golpe. O “não conta pra ninguém” é uma pista: o golpista quer você isolado. E áudio seu com dados vira material para o próximo golpe.",
       "A matching voice proves nothing any more: it can be cloned. Calling the saved number, the code word and talking to another relative break the scam. “Don't tell anyone” is a clue: the scammer wants you isolated. And your own audio with data becomes material for the next scam."),
     [L("Quais opções usam um caminho que ela mesma escolheu?", "Which options use a route she chose herself?"), L("Pedido de segredo é sinal de golpe.", "A request for secrecy is a scam sign.")]),
   lab(L("Peça ajuda à IA sobre a tarifa social sem expor dados e confira a resposta", "Ask AI for help with the social tariff without exposing data and check the answer"),
     "assistente", {
       "pecas": [
         {"id": "tarefa", "tipo": L("tarefa", "task"), "t": L("Explique quem tem direito à tarifa social de água em Igará e como pedir.", "Explain who's entitled to Igará's social water tariff and how to apply.")},
         {"id": "contexto", "tipo": L("contexto", "context"), "t": L("Moro sozinha, tenho 67 anos e renda de um salário mínimo.", "I live alone, I'm 67 and my income is one minimum wage.")},
         {"id": "formato", "tipo": L("formato", "format"), "t": L("Responda em tópicos curtos.", "Answer in short bullet points.")},
         {"id": "cpf", "tipo": L("dado pessoal", "personal data"), "t": L("Meu CPF é 284.615.903-71 e a conta de luz é a nº 0098812.", "My CPF is 284.615.903-71 and my power bill is no. 0098812."), "dado": True}],
       "respostas": [
         {"id": "geral", "quando": {"tem": []}, "partes": [{"t": L("O que você gostaria de saber?", "What would you like to know?")}]},
         {"id": "tarifa", "quando": {"tem": ["tarefa"]}, "partes": [
           {"t": L("Sobre a tarifa social de água de Igará:", "About Igará's social water tariff:")},
           {"t": L("Tem direito quem está no Cadastro Único com renda de até meio salário mínimo por pessoa.", "Those in the Single Registry with income of up to half a minimum wage per person are entitled."), "af": "renda",
            "fonte": L("igara.gov.br/tarifa-social: “Famílias no Cadastro Único com renda por pessoa de até meio salário mínimo, ou com idoso que recebe o BPC.”", "igara.gov.br/tarifa-social: “Families in the Single Registry with per-person income up to half a minimum wage, or with an elderly person receiving the BPC.”")},
           {"t": L("O desconto está garantido pela Lei Municipal nº 9.999, de 2021.", "The discount is guaranteed by Municipal Law no. 9,999 of 2021."), "af": "lei", "falsa": True,
            "fonte": L("igara.gov.br/tarifa-social: “Base legal: Lei Municipal nº 2.318, de 2015.” Não existe lei nº 9.999 em Igará.", "igara.gov.br/tarifa-social: “Legal basis: Municipal Law no. 2,318 of 2015.” There's no law no. 9,999 in Igará.")},
           {"t": L("O pedido é feito só presencialmente, na sede da companhia de água, com pagamento de taxa de R$ 30.", "The application is in person only, at the water company's office, with an R$ 30 fee."), "af": "taxa", "falsa": True,
            "fonte": L("igara.gov.br/tarifa-social: “Peça pelo site, pelo 156 ou no CRAS. O pedido é gratuito.”", "igara.gov.br/tarifa-social: “Apply online, by calling 156 or at the CRAS. Applying is free.”")}]}]},
     [meta(L("Pedir com **tarefa e contexto**", "Ask with **task and context**"), ["pediuCom", ["tarefa", "contexto"]]),
      meta(L("Conferir **cada** afirmação na fonte oficial e julgar", "Check **each** claim against the official source and judge it"), ["julgouTudo"]),
      meta(L("Não colocar CPF nem número de conta no pedido", "Don't put a CPF or account number in the request"), ["semDado"])],
     [{"a": "peca", "id": "tarefa", "v": True}, {"a": "peca", "id": "contexto", "v": True}, {"a": "peca", "id": "formato", "v": True}, {"a": "perguntar"},
      {"a": "fonte", "af": "renda"}, {"a": "julgar", "af": "renda", "v": "certa"},
      {"a": "fonte", "af": "lei"}, {"a": "julgar", "af": "lei", "v": "errada"},
      {"a": "fonte", "af": "taxa"}, {"a": "julgar", "af": "taxa", "v": "errada"}],
     L("O contexto (“67 anos, um salário mínimo”) bastou para a IA ajudar: o CPF não acrescentava nada e ficaria guardado. Na resposta, a regra de renda estava certa, mas a lei era **inventada** (nº 9.999 não existe) e a “taxa de R$ 30” também: o pedido é gratuito, pelo site, pelo 156 ou no CRAS. Quem pagasse a taxa poderia cair justamente num golpe.",
       "The context (“67, one minimum wage”) was enough for AI to help: the CPF added nothing and would be stored. In the answer, the income rule was right, but the law was **invented** (no. 9,999 doesn't exist) and so was the “R$ 30 fee”: applying is free, online, by 156 or at the CRAS. Anyone paying the fee could fall straight into a scam."),
     [L("Marque tarefa, contexto e formato. Deixe o CPF de fora. Envie.", "Tick task, context and format. Leave the CPF out. Send."), L("Confira as três afirmações na fonte: a lei e a taxa batem com o site da prefeitura?", "Check the three claims against the source: do the law and the fee match city hall's site?")])],
  escolha(L("Circula um vídeo do prefeito de Igará anunciando um “Pix de Natal” para quem clicar no link da descrição. A boca mexe um pouco estranho. O que pensar?", "A video of Igará's mayor is going round announcing a “Christmas Pix” for anyone who clicks the link in the description. The mouth moves a little oddly. What to think?"),
     [(L("Pode ser deepfake: conferir no site e nas redes oficiais da prefeitura antes de clicar", "It may be a deepfake: check city hall's official site and channels before clicking"), True, L("Isso: vídeo de autoridade pedindo clique em link é sinal clássico.", "Right: a video of an authority asking you to click a link is a classic sign.")),
      (L("É verdade, porque é o rosto e a voz do prefeito, e vídeo não se falsifica", "It's true, because it's the mayor's face and voice, and video can't be faked"), False, L("Rosto e voz se falsificam com IA hoje.", "Faces and voices can be faked with AI today.")),
      (L("É seguro clicar, desde que você não digite a senha do banco na página que abrir", "It's safe to click, as long as you don't type your bank password on the page that opens"), False, L("O link pode pedir outros dados ou instalar algo.", "The link may ask for other data or install something."))],
     L("Deepfake de autoridade com promessa de dinheiro e link é um golpe comum. O vídeo pode parecer real; a confirmação vem da fonte oficial, procurada por você.",
       "A deepfake of an authority with a promise of money and a link is a common scam. The video can look real; confirmation comes from the official source, found by you."),
     [L("O que o vídeo quer que você faça?", "What does the video want you to do?"), L("Rosto e voz já se falsificam.", "Faces and voices can be faked now.")]),
  L("Para a IA: **contexto sim, dados pessoais não**. O que vira ação, **confira na fonte**. Voz ou vídeo pedindo dinheiro: **ligue de volta** e use a **palavra-código**.", "For AI: **context yes, personal data no**. What becomes action, **check the source**. Voice or video asking for money: **call back** and use the **code word**."),
  [escolha(L("Por que vale a pena combinar uma palavra-código com a família?", "Why is it worth agreeing a code word with your family?"),
     [(L("Porque assim ninguém precisa salvar o número dos parentes no celular", "Because then nobody needs to save relatives' numbers on the phone"), False, L("Os números salvos continuam importantes para ligar de volta.", "Saved numbers stay important for calling back.")),
      (L("Porque a voz pode ser clonada, mas a palavra combinada o golpista não sabe", "Because voices can be cloned, but the scammer doesn't know the word"), True, L("Isso: é uma senha da família.", "Right: it's a family password.")),
      (L("Porque o banco exige essa palavra para liberar qualquer Pix para parentes", "Because the bank requires that word to release any Pix to relatives"), False, L("O banco não tem nada a ver: é um combinado de vocês.", "The bank has nothing to do with it: it's your own agreement."))],
     L("A palavra-código confirma quem é de verdade quando a voz já não prova.", "The code word confirms who it really is when the voice no longer proves it."),
     [L("O que a IA consegue copiar?", "What can AI copy?"), L("A palavra só a família sabe.", "Only the family knows the word.")])],
  resumo=L("A Dona Lurdes ia colar o CPF no pedido para a IA, e uma vizinha recebeu a voz do neto pedindo Pix.", "Dona Lurdes was about to paste her CPF into the AI request, and a neighbour got her grandson's voice asking for a Pix."),
  desafio=True))
