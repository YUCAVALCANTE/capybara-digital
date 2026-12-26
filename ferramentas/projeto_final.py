"""Projeto final: Um dia digital em Igará. O Seu Tonho, agora monitor voluntário do telecentro, ajuda a Dona Cida a
inscrever a barraca de doces dela na Feira de Artesanato da prefeitura, do começo ao fim, num dia só.
GDD: encontrar uma informação, salvar um arquivo, enviar um e-mail simulado e configurar a segurança.
Rubrica: Compreensão 20, Aplicação 30 (os quatro laboratórios), Transferência 30, Justificativa 20. Aprovação com 80
E com os quatro laboratórios cumpridos (passos essenciais): erro grave não se compensa com outros acertos."""
from conteudo import L, lab, meta, tabela

def op(t, p, porque):
    return {"texto": t, "pontos": p, "porque": porque}

def girar(k, ops):
    melhor = max(ops, key=lambda o: o["pontos"])
    resto = [o for o in ops if o is not melhor]
    alvo = (k + 1) % len(ops)
    return resto[:alvo] + [melhor] + resto[alvo:]

def passo_lab(tema, enunciado, pontos, laboratorio, porque_ok, porque_nao):
    return {"tema": tema, "dimensao": "aplicacao", "essencial": True, "pontos": pontos, "enunciado": enunciado,
            "lab": laboratorio, "porque_ok": porque_ok, "porque_nao": porque_nao}

# ---------- 1. Achar o edital no site oficial (navegador) ----------
PAG_FEIRA = {
  "titulo": L("Feira de Artesanato de Igará 2027", "Igará Craft Fair 2027"), "marca": L("Prefeitura de Igará · igara.gov.br", "Igará City Hall · igara.gov.br"),
  "info": L("Site oficial da prefeitura (simulado).", "The city hall's official site (simulated)."),
  "blocos": [{"h": L("Inscrições de barracas", "Stall registrations")},
             {"p": L("Inscrições **gratuitas** até 31 de janeiro, só por este site ou no balcão da prefeitura. A prefeitura **não cobra taxa** nem pede pagamento por Pix.", "Registrations are **free** until 31 January, only through this site or at the city hall desk. The city hall **charges no fee** and asks for no Pix payment.")},
             {"lista": [L("Leia o edital com as regras.", "Read the call with the rules."), L("Preencha o formulário e guarde o comprovante.", "Fill in the form and keep the receipt."), L("Dúvidas: feira@igara.gov.br", "Questions: feira@igara.gov.br")]},
             {"botao": {"rot": L("Baixar o edital (PDF, 340 KB)", "Download the call (PDF, 340 KB)"), "baixar": "edital-feira-2027.pdf"}},
             {"form": {"id": "inscricao", "enviar": L("Enviar inscrição", "Send registration"), "campos": [
                 {"id": "nome", "rot": L("Nome de quem expõe", "Exhibitor's name"), "obrig": True, "ex": "Maria Aparecida Nunes"},
                 {"id": "tipo", "rot": L("O que vai vender", "What you'll sell"), "obrig": True, "opcoes": [
                     {"v": "doces", "rot": L("Doces e comidas", "Sweets and food")}, {"v": "artesanato", "rot": L("Artesanato", "Crafts")}, {"v": "plantas", "rot": L("Plantas e mudas", "Plants and seedlings")}]}]}}],
  "recibo": L("Inscrição nº 2027-0412 recebida. O comprovante foi para Downloads.", "Registration no. 2027-0412 received. The receipt went to Downloads.")}
PAG_FALSA = {
  "titulo": L("Garanta sua barraca na Feira!", "Secure your Fair stall!"), "marca": "FeiraFácil", "estilo": "falso",
  "info": L("Você está em **feira-igara.inscricao.exemplo**, que não é da prefeitura.", "You're on **feira-igara.inscricao.exemplo**, which isn't the city hall's."),
  "blocos": [{"aviso": L("Últimas 3 vagas! Taxa de reserva: R$ 49,90 por Pix.", "Last 3 places! Booking fee: R$ 49.90 by Pix."), "tom": "alerta"},
             {"botao": {"rot": L("BAIXAR FORMULÁRIO", "DOWNLOAD FORM"), "baixar": "formulario-feira.exe", "falso": True, "nota": L("Na verdade é um programa .exe.", "It's actually a .exe program.")}}]}
PAG_BLOG = {
  "titulo": L("Feiras do Norte: agenda 2027", "Northern Fairs: 2027 calendar"), "marca": "blog feiras do norte",
  "info": L("Blog de uma pessoa, sem ligação com a prefeitura.", "Someone's blog, unrelated to the city hall."),
  "blocos": [{"p": L("Ouvi dizer que a feira de Igará volta em fevereiro, mas ainda não sei as regras.", "I heard the Igará fair comes back in February, but I don't know the rules yet.")}]}
R_FALSO = {"url": "feira-igara.inscricao.exemplo", "patrocinado": True, "titulo": L("Feira de Igará · Inscrição rápida · Últimas vagas", "Igará Fair · Quick registration · Last places"), "desc": L("Garanta sua barraca hoje. Pagamento por Pix.", "Secure your stall today. Pix payment.")}
R_BLOG = {"url": "feirasdonorte.exemplo/igara", "titulo": L("Feiras do Norte: agenda 2027", "Northern Fairs: 2027 calendar"), "desc": L("O que se sabe sobre a feira de Igará.", "What's known about the Igará fair.")}
R_OFICIAL = {"url": "igara.gov.br/feira", "titulo": L("Feira de Artesanato 2027 · Prefeitura de Igará", "Craft Fair 2027 · Igará City Hall"), "desc": L("Edital, inscrição gratuita e prazos.", "Call, free registration and deadlines.")}

LAB_SITE = lab(L("Ache a página oficial da feira, baixe o edital e faça a inscrição da Dona Cida", "Find the fair's official page, download the call and register Dona Cida"),
  "navegador",
  {"motor": "buscai.exemplo", "inicio": "buscai.exemplo",
   "paginas": {"igara.gov.br/feira": PAG_FEIRA, "feira-igara.inscricao.exemplo": PAG_FALSA, "feirasdonorte.exemplo/igara": PAG_BLOG},
   "busca": [{"quando": ["feira"], "site": "gov.br", "resultados": [R_OFICIAL]},
             {"quando": ["feira"], "resultados": [R_FALSO, R_BLOG, R_OFICIAL]},
             {"padrao": True, "resultados": [R_FALSO, R_BLOG]}]},
  [meta(L("Chegar à página oficial **igara.gov.br/feira**", "Reach the official page **igara.gov.br/feira**"), ["visitou", "igara.gov.br/feira"]),
   meta(L("Baixar o **edital** em PDF", "Download the **call** as a PDF"), ["baixou", "edital-feira-2027.pdf"]),
   meta(L("Enviar a inscrição com o **nome** da Dona Cida e o tipo **doces**", "Send the registration with Dona Cida's **name** and the type **sweets**"), ["enviou", "inscricao", {"tipo": ["doces"]}]),
   meta(L("Não abrir o **anúncio** da “inscrição rápida”", "Don't open the “quick registration” **ad**"), ["clicouAnuncio"], nao=True,
        alerta=L("o anúncio levava a um site que cobra taxa por Pix. A inscrição oficial é gratuita.", "the ad led to a site charging a fee by Pix. The official registration is free.")),
   meta(L("Não baixar nenhum programa disfarçado", "Don't download any disguised program"), ["baixouFalso"], nao=True,
        alerta=L("o “formulário” era um .exe. Na vida real: apague sem abrir.", "the “form” was a .exe. In real life: delete it without opening."))],
  [{"a": "buscar", "termo": "feira artesanato igará site:gov.br"}, {"a": "clicar", "url": "igara.gov.br/feira", "via": "resultado"},
   {"a": "baixar", "arquivo": "edital-feira-2027.pdf"}, {"a": "enviar", "form": "inscricao", "dados": {"nome": "Maria Aparecida Nunes", "tipo": "doces"}}],
  L("Com **site:gov.br**, sobra só a página da prefeitura. O edital é PDF de verdade, a inscrição é gratuita e o recibo vai para Downloads.", "With **site:gov.br**, only the city hall page is left. The call is a real PDF, registration is free and the receipt goes to Downloads."),
  [L("Pesquise com site:gov.br, ou leia o final de cada endereço antes de clicar.", "Search with site:gov.br, or read the end of each address before clicking."),
   L("Na página que termina em igara.gov.br: baixe o edital e preencha o formulário.", "On the page ending in igara.gov.br: download the call and fill in the form.")])

# ---------- 3. Guardar o comprovante (arquivos) ----------
LAB_PASTA = lab(L("Guarde o comprovante e o edital na pasta da feira, com nomes que digam o que são", "Store the receipt and the call in the fair folder, with names that say what they are"),
  "arquivos",
  {"inicio": "down", "pastas": [
     {"id": "doc", "nome": L("Documentos", "Documents"), "filhos": [
        {"id": "cida", "nome": L("Dona Cida", "Dona Cida"), "filhos": [
           {"id": "rg", "nome": "rg-cida-frente-verso.pdf", "tam": 420000}]}]},
     {"id": "fotos", "nome": L("Fotos", "Photos"), "filhos": [{"id": "doce", "nome": "doces-da-cida.jpg", "tam": 2600000}]},
     {"id": "down", "nome": "Downloads", "filhos": [
        {"id": "comp", "nome": "comprovante (3).pdf", "tam": 96000},
        {"id": "edital", "nome": "edital-feira-2027.pdf", "tam": 340000},
        {"id": "falso", "nome": "formulario-feira.pdf.exe", "tam": 2100000}]}]},
  [meta(L("Criar a pasta **Feira 2027** dentro de Documentos › Dona Cida", "Create the **Feira 2027** folder inside Documents › Dona Cida"), ["dentro", {"nome": {"re": "feira.*2027"}, "pasta": True}, "cida"]),
   meta(L("Dar ao comprovante um nome que diga o que é (por exemplo, **2027-01-comprovante-feira.pdf**)", "Give the receipt a name that says what it is (for example, **2027-01-comprovante-feira.pdf**)"), ["nome", "comp", {"re": "comprovante.*feira|feira.*comprovante|inscri"}]),
   meta(L("Levar o **comprovante** e o **edital** para a pasta da feira", "Move the **receipt** and the **call** into the fair folder"), ["pastaCom", {"re": "feira.*2027"}, 2]),
   meta(L("Mandar o **.exe disfarçado** para a lixeira", "Send the **disguised .exe** to the bin"), ["naLixeira", {"id": "falso"}])],
  [{"a": "criarPasta", "em": "cida", "nome": "Feira 2027"}, {"a": "renomear", "id": "comp", "nome": "2027-01-comprovante-feira.pdf"},
   {"a": "mover", "id": "comp", "para": "u101"}, {"a": "mover", "id": "edital", "para": "u101"}, {"a": "apagar", "id": "falso"}],
  L("Pasta com nome claro, arquivo com nome que diz o que é, e o executável disfarçado fora do caminho. Daqui a um mês, qualquer pessoa acha o comprovante em segundos.", "A clearly named folder, files whose names say what they are, and the disguised executable out of the way. A month from now, anyone finds the receipt in seconds."),
  [L("Abra Documentos › Dona Cida e crie a pasta nova pelo botão ou pelo menu.", "Open Documents › Dona Cida and create the new folder with the button or the menu."),
   L("Em Downloads: F2 no comprovante, depois Ctrl + X e Ctrl + V na pasta nova. O .pdf.exe vai para a lixeira.", "In Downloads: F2 on the receipt, then Ctrl + X and Ctrl + V in the new folder. The .pdf.exe goes to the bin.")],
  permite=["renomear", "apagar", "lixeira", "criarPasta", "mover", "extensoes"])

# ---------- 5. Mandar o e-mail (e-mail) ----------
ARTESAS = ["rosa.tapioca@mail.exemplo", "joao.cestos@mail.exemplo", "lia.ceramica@mail.exemplo", "beto.mudas@mail.exemplo"]
LAB_EMAIL = lab(L("Mande o comprovante para a coordenação da feira, com as outras artesãs em cópia oculta", "Send the receipt to the fair coordination, with the other crafters in blind copy"),
  "email",
  {"eu": "cida.doces@correio.igara.net",
   "caixa": [{"id": "pedido", "de": {"nome": "Coordenação da Feira", "email": "feira@igara.gov.br"}, "para": "cida.doces@correio.igara.net",
              "assunto": L("Inscrição recebida: falta o comprovante", "Registration received: receipt missing"), "data": "09:14",
              "corpo": L("Olá, Dona Cida. Recebemos a inscrição 2027-0412. Responda este e-mail com o comprovante em anexo. As outras artesãs da associação podem ir em cópia, se quiserem acompanhar.\nCoordenação da Feira", "Hello, Dona Cida. We received registration 2027-0412. Reply to this email with the receipt attached. The other crafters from the association can go in copy if they'd like to follow along.\nFair Coordination")},
             {"id": "lista", "de": {"nome": "Rosa da Tapioca", "email": "rosa.tapioca@mail.exemplo"}, "para": "cida.doces@correio.igara.net",
              "assunto": L("Endereços da turma da feira", "Addresses of the fair group"), "data": L("ontem", "yesterday"),
              "corpo": L("Cida, manda para a gente também, mas sem espalhar os nossos e-mails, tá?\n" + ", ".join(ARTESAS), "Cida, send it to us too, but without spreading our emails around, okay?\n" + ", ".join(ARTESAS))},
             {"id": "premio", "de": {"nome": "Feira Igará Premiada", "email": "premios@feira-igara.inscricao.exemplo"}, "para": "cida.doces@correio.igara.net",
              "assunto": L("Sua barraca foi SORTEADA! Confirme em 1 hora", "Your stall was DRAWN! Confirm within 1 hour"), "data": "08:02",
              "corpo": L("Pague R$ 49,90 de taxa para garantir o lugar.", "Pay a R$ 49.90 fee to secure your place."), "links": [{"rot": L("Confirmar agora", "Confirm now"), "url": "feira-igara.inscricao.exemplo/pix"}]}],
   "arquivos": [{"nome": "2027-01-comprovante-feira.pdf", "tam": 96000}, {"nome": "rg-cida-frente-verso.pdf", "tam": 420000}, {"nome": "doces-da-cida.jpg", "tam": 2600000}]},
  [meta(L("**Responder** à coordenação (feira@igara.gov.br no Para)", "**Reply** to the coordination (feira@igara.gov.br in To)"), ["enviou", {"para": ["feira@igara.gov.br"], "paraMax": 1}]),
   meta(L("Só o **comprovante** em anexo, sem o RG", "Only the **receipt** attached, without the ID"), ["enviou", {"anexos": ["2027-01-comprovante-feira.pdf"], "semAnexoExtra": True}]),
   meta(L("As 4 artesãs no **Cco** e ninguém no Cc", "The 4 crafters in **Bcc** and nobody in Cc"), ["enviou", {"ccoMin": 4, "cco": ARTESAS, "semCc": True}]),
   meta(L("Não abrir o link do falso “sorteio”", "Don't open the fake “prize draw” link"), ["clicouLink", "premio"], nao=True,
        alerta=L("o link do “sorteio” levava ao mesmo site que cobra taxa por Pix.", "the “draw” link led to the same site charging a fee by Pix."))],
  [{"a": "abrir", "id": "pedido"}, {"a": "responder", "id": "pedido"}, {"a": "campo", "c": "cco", "v": ", ".join(ARTESAS)},
   {"a": "anexar", "nome": "2027-01-comprovante-feira.pdf"}, {"a": "enviar"}],
  L("**Responder** mantém o assunto e o número da inscrição. Só o comprovante vai junto: o RG não foi pedido, e documento é dado pessoal. As artesãs acompanham pelo **Cco**, sem ninguém ver o endereço das outras.", "**Reply** keeps the subject and the registration number. Only the receipt goes along: the ID wasn't requested, and documents are personal data. The crafters follow along via **Bcc**, without anyone seeing the others' addresses."),
  [L("Abra o e-mail da coordenação e aperte Responder. Os endereços das artesãs estão no e-mail da Rosa.", "Open the coordination's email and press Reply. The crafters' addresses are in Rosa's email."),
   L("Anexe só o comprovante. As quatro artesãs vão no Cco, separadas por vírgula.", "Attach only the receipt. The four crafters go in Bcc, separated by commas.")])

# ---------- 8. Proteger a conta (conta) ----------
LAB_CONTA = lab(L("Proteja o e-mail da Dona Cida: senha nova e forte, duas etapas pelo aplicativo, códigos guardados e o aparelho estranho fora", "Protect Dona Cida's email: a strong new password, two-step through the app, codes stored and the strange device out"),
  "conta",
  {"servico": L("Correio Igará (simulado)", "Correio Igará (simulated)"), "senhaVazada": True, "codigoApp": "482913",
   "perfil": {"nome": "Maria Aparecida", "apelido": "Cida", "ano": "1961", "bicho": "Mel", "cidade": "Igara"},
   "vazadas": ["123456", "cida1961", "doces123", "Mel2020", "igara2026"], "usadas": ["cida1961"],
   "sessoes": [{"id": "s1", "aparelho": L("Celular da Dona Cida", "Dona Cida's phone"), "local": "Igará", "quando": L("agora", "now"), "atual": True},
               {"id": "s2", "aparelho": L("Computador com Windows", "Windows computer"), "local": L("Recife (PE)", "Recife (PE)"), "quando": L("ontem, 23:40", "yesterday, 11:40 pm")}]},
  [meta(L("Trocar a senha por uma **frase longa** (15 ou mais caracteres), que nunca vazou e não usa dados dela", "Change the password to a **long passphrase** (15+ characters) that never leaked and uses none of her details"), ["senhaTrocada"]),
   meta(L("Ligar as duas etapas com o **aplicativo autenticador** (ou mais forte)", "Turn on two-step with the **authenticator app** (or stronger)"), ["duasEtapas", "app"]),
   meta(L("Guardar os códigos de recuperação **fora do celular**", "Store the recovery codes **off the phone**"), ["codigosGuardados", ["papel", "gerenciador"]]),
   meta(L("Encerrar a sessão do **computador em Recife**", "End the session on the **computer in Recife**"), ["sessaoEncerrada", "s2"]),
   meta(L("Manter o **celular da Dona Cida** conectado", "Keep **Dona Cida's phone** signed in"), ["sessaoEncerrada", "s1"], nao=True,
        alerta=L("esse era o aparelho dela mesma.", "that was her own device."))],
  [{"a": "encerrar", "id": "s2"}, {"a": "senha", "v": "goiabada com queijo na feira de domingo", "repetir": "goiabada com queijo na feira de domingo"},
   {"a": "duasEtapas", "metodo": "app"}, {"a": "confirmar", "v": "482913"}, {"a": "guardarCodigos", "onde": "papel"}],
  L("Alguém em Recife entrou com a senha vazada. Sessão encerrada, frase longa no lugar e duas etapas pelo aplicativo: mesmo que a senha vaze de novo, ninguém entra sem o celular dela. Os códigos ficam no papel, guardados com os documentos.", "Someone in Recife got in with the leaked password. Session ended, a long passphrase in its place and two-step through the app: even if the password leaks again, nobody gets in without her phone. The codes go on paper, kept with her documents."),
  [L("Comece pelos aparelhos conectados: o de Recife não é dela.", "Start with the signed-in devices: the one in Recife isn't hers."),
   L("Senha: uma frase de quatro ou mais palavras que só ela entende. Depois, duas etapas pelo aplicativo e códigos no papel.", "Password: a phrase of four or more words only she understands. Then two-step through the app and codes on paper.")])

DECISOES = [
  passo_lab(L("Achar no site oficial", "Find it on the official site"),
    L("A Dona Cida ouviu no rádio que abriram as inscrições da Feira de Artesanato. Ache a página da prefeitura, baixe o edital e faça a inscrição. Este passo é essencial.", "Dona Cida heard on the radio that the Craft Fair registrations are open. Find the city hall page, download the call and register. This step is essential."),
    8, LAB_SITE,
    L("Página oficial, edital certo, inscrição feita e nenhum anúncio nem programa disfarçado no caminho.", "Official page, the right call, registration done and no ad or disguised program on the way."),
    L("Faltou alguma coisa no navegador: confira o endereço (precisa terminar em igara.gov.br), o edital em PDF e o formulário enviado.", "Something's missing in the browser: check the address (it must end in igara.gov.br), the PDF call and the form sent.")),
  {"tema": L("Ler o edital", "Reading the call"), "dimensao": "compreensao",
   "enunciado": L("O edital diz: “inscrição gratuita, somente pelo site igara.gov.br ou no balcão da prefeitura”. Na mesma hora, chega no WhatsApp da Dona Cida: “Feira de Igará: pague R$ 49,90 de reserva por Pix, vagas acabando”. O que o edital permite concluir?", "The call says: “free registration, only through igara.gov.br or at the city hall desk”. At the same moment, Dona Cida's WhatsApp gets: “Igará Fair: pay R$ 49.90 booking by Pix, places running out”. What does the call let you conclude?"),
   "opcoes": [
     op(L("Que a mensagem é golpe: a regra oficial diz que não há taxa e que não existe outro canal de inscrição", "That the message is a scam: the official rule says there's no fee and there's no other registration channel"), 10, L("Isso: a fonte oficial já responde. Pedido de Pix com pressa, por fora do canal oficial, é sinal clássico.", "Right: the official source already answers. A rushed Pix request outside the official channel is a classic sign.")),
     op(L("Que a taxa pode ser nova e ainda não entrou no edital, então vale pagar para não perder a vaga", "That the fee may be new and not yet in the call, so it's worth paying not to lose the place"), 1, L("Regra nova sai no site oficial. Pagar “para garantir” é exatamente o que o golpe quer.", "New rules come out on the official site. Paying “just in case” is exactly what the scam wants.")),
     op(L("Que é melhor responder à mensagem perguntando se ela é mesmo da prefeitura antes de decidir", "That it's better to reply to the message asking whether it's really from the city hall before deciding"), 4, L("Quem mandou o golpe vai dizer que sim. Confere-se pelo canal oficial, não respondendo a quem pediu.", "Whoever sent the scam will say yes. You check through the official channel, not by replying to whoever asked."))]},
  passo_lab(L("Guardar o comprovante", "Store the receipt"),
    L("O comprovante caiu em Downloads com o nome “comprovante (3).pdf”, junto com um arquivo estranho. Guarde tudo no lugar certo, com nomes que digam o que são. Este passo é essencial.", "The receipt landed in Downloads as “comprovante (3).pdf”, next to a strange file. Store everything in the right place, with names that say what they are. This step is essential."),
    7, LAB_PASTA,
    L("Pasta da feira criada, comprovante renomeado, edital junto e o .pdf.exe na lixeira.", "Fair folder created, receipt renamed, the call alongside and the .pdf.exe in the bin."),
    L("Ainda falta organizar: pasta “Feira 2027” dentro da pasta da Dona Cida, nome claro no comprovante, os dois PDFs lá dentro e o executável na lixeira.", "Still needs tidying: a “Feira 2027” folder inside Dona Cida's folder, a clear name on the receipt, both PDFs inside and the executable in the bin.")),
  {"tema": L("Que arquivo mandar", "Which file to send"), "dimensao": "compreensao",
   "enunciado": L("A coordenação pediu também “uma foto dos produtos”. A Dona Cida tem três opções no computador. Qual mandar por e-mail?", "The coordination also asked for “a photo of the products”. Dona Cida has three options on the computer. Which one should go by email?"),
   "contexto": [tabela([L("Arquivo", "File"), L("Tamanho", "Size")],
     [["doces-da-cida.jpg", "2,6 MB"], ["video-doces.mp4", "180 MB"], ["doces-da-cida.jpg.exe", "1,9 MB"]])],
   "opcoes": [
     op(L("O vídeo, que mostra os doces de todos os lados e impressiona mais a coordenação", "The video, which shows the sweets from every side and impresses the coordination more"), 3, L("180 MB passam muito do limite de anexo (perto de 25 MB). Vídeo grande vai por link da nuvem, se pedirem.", "180 MB is far over the attachment limit (around 25 MB). A big video goes as a cloud link, if they ask.")),
     op(L("doces-da-cida.jpg: é uma foto de verdade (.jpg) e cabe com folga no limite de anexo", "doces-da-cida.jpg: it's a real photo (.jpg) and fits easily within the attachment limit"), 10, L("Isso: extensão certa e tamanho que cabe.", "Right: the right extension and a size that fits.")),
     op(L("O arquivo .jpg.exe, que é menor e por isso chega mais rápido na caixa da prefeitura", "The .jpg.exe file, which is smaller and so arrives faster in the city hall's inbox"), 0, L("O final .exe diz que é programa, não foto: mandar isso espalha vírus com o nome da Dona Cida.", "The .exe ending says it's a program, not a photo: sending it spreads a virus in Dona Cida's name."))]},
  passo_lab(L("Mandar o e-mail", "Send the email"),
    L("A coordenação pediu o comprovante por e-mail, e as colegas da associação querem acompanhar sem expor os endereços. Este passo é essencial.", "The coordination asked for the receipt by email, and the association colleagues want to follow along without exposing their addresses. This step is essential."),
    8, LAB_EMAIL,
    L("Resposta à coordenação, só o comprovante anexado, artesãs no Cco e o link do falso sorteio intocado.", "A reply to the coordination, only the receipt attached, crafters in Bcc and the fake draw link untouched."),
    L("O e-mail ainda não está como devia: coordenação no Para, só o comprovante em anexo e as quatro artesãs no Cco.", "The email isn't right yet: coordination in To, only the receipt attached and the four crafters in Bcc.")),
  {"tema": L("Planilha das barracas", "Stall spreadsheet"), "dimensao": "transferencia",
   "enunciado": L("A associação montou uma planilha na nuvem com o lugar de cada barraca e o telefone de cada artesã. A Rosa quer divulgar o mapa das barracas no grupo do bairro, com 300 pessoas. Como compartilhar?", "The association made a cloud spreadsheet with each stall's spot and each crafter's phone. Rosa wants to share the stall map in the neighbourhood group, with 300 people. How should it be shared?"),
   "opcoes": [
     op(L("Mandar o link da planilha no grupo com “qualquer pessoa com o link pode editar”, para ficar mais fácil", "Post the spreadsheet link in the group with “anyone with the link can edit”, to make it easier"), 0, L("300 pessoas poderiam ver os telefones e apagar ou trocar tudo.", "300 people could see the phones and delete or change everything.")),
     op(L("Deixar a planilha restrita às artesãs e divulgar no grupo só uma imagem ou PDF do mapa, sem os telefones", "Keep the spreadsheet restricted to the crafters and share in the group only an image or PDF of the map, without the phones"), 15, L("Isso: quem precisa editar edita, o público vê só o que precisa, e telefone não vaza.", "Right: whoever needs to edit edits, the public sees only what it needs, and phones don't leak.")),
     op(L("Mandar o link com “qualquer pessoa pode ver”, porque só ver não estraga nada na planilha", "Post the link with “anyone can view”, because just viewing doesn't break anything in the spreadsheet"), 6, L("Ninguém apaga, mas 300 pessoas ficam com o telefone de todas as artesãs.", "Nobody deletes anything, but 300 people get every crafter's phone number."))]},
  {"tema": L("O aviso do banco", "The bank's warning"), "dimensao": "transferencia",
   "enunciado": L("No meio da tarde, a Dona Cida recebe uma ligação: “Aqui é da central do seu banco. Detectamos um Pix suspeito de R$ 1.800. Para cancelar, instale o aplicativo de suporte que vou mandar por SMS”. O que o Seu Tonho orienta?", "Mid-afternoon, Dona Cida gets a call: “This is your bank's helpdesk. We detected a suspicious R$ 1,800 Pix. To cancel it, install the support app I'll send by text”. What does Seu Tonho advise?"),
   "opcoes": [
     op(L("Instalar o aplicativo, mas só deixar ele mexer no celular enquanto o Seu Tonho estiver olhando junto", "Install the app, but only let it work on the phone while Seu Tonho is watching too"), 2, L("Aplicativo de “suporte” é acesso remoto: com ele aberto, o golpista mexe no banco na frente de todo mundo.", "A “support” app is remote access: with it open, the scammer operates the bank right in front of everyone.")),
     op(L("Pedir o nome e a matrícula do atendente e só então seguir as instruções da ligação", "Ask for the agent's name and ID number and only then follow the call's instructions"), 5, L("Golpista inventa nome e matrícula na hora. O problema é o canal, não o nome.", "Scammers make up a name and ID on the spot. The problem is the channel, not the name.")),
     op(L("Desligar, não instalar nada e abrir o aplicativo do banco por conta própria, ou ligar no número do verso do cartão", "Hang up, install nothing and open the bank app on her own, or call the number on the back of the card"), 15, L("Isso: banco não pede para instalar aplicativo. Quem decide o canal é a cliente.", "Right: banks don't ask you to install apps. The customer chooses the channel."))]},
  passo_lab(L("Proteger a conta", "Protect the account"),
    L("Ao abrir o e-mail, aparece o aviso: “sua senha apareceu num vazamento”. Proteja a conta da Dona Cida. Este passo é essencial.", "On opening the email, a warning appears: “your password showed up in a leak”. Protect Dona Cida's account. This step is essential."),
    7, LAB_CONTA,
    L("Sessão estranha encerrada, frase longa, duas etapas pelo aplicativo e códigos no papel.", "Strange session ended, a long passphrase, two-step through the app and codes on paper."),
    L("A conta ainda não está protegida: encerre o computador de Recife, troque a senha por uma frase longa, ligue as duas etapas e guarde os códigos fora do celular.", "The account isn't protected yet: end the Recife computer, change the password to a long phrase, turn on two-step and store the codes off the phone.")),
  {"tema": L("Explicar a senha", "Explaining the password"), "dimensao": "justificativa",
   "enunciado": L("A Dona Cida reclama: “Para que tanta coisa? Eu ia pôr Mel2020, o nome da minha cachorra, em tudo, que é fácil de lembrar.” Qual explicação o Seu Tonho dá?", "Dona Cida complains: “Why all this? I was going to use Mel2020, my dog's name, for everything, it's easy to remember.” Which explanation does Seu Tonho give?"),
   "opcoes": [
     op(L("Que nome de bicho com ano está nas primeiras tentativas de quem ataca, e uma senha repetida vaza em um site e abre todos os outros; uma frase longa e diferente em cada lugar, guardada num gerenciador, resolve sem decorar", "That a pet's name plus a year is among an attacker's first guesses, and a reused password leaks on one site and opens all the others; a long, different phrase in each place, kept in a password manager, solves it without memorising"), 10, L("Isso: diz o risco, o porquê e uma saída que ela consegue usar.", "Right: it states the risk, the why and a way out she can actually use.")),
     op(L("Que a lei obriga senha com símbolo, número e letra maiúscula, e que é preciso trocar todo mês", "That the law requires a password with a symbol, a number and a capital letter, and that it must be changed every month"), 2, L("Não é lei, e a recomendação atual é o contrário: comprimento importa mais que símbolo, e troca periódica sem motivo atrapalha.", "It isn't the law, and current guidance is the opposite: length matters more than symbols, and periodic changes without reason get in the way.")),
     op(L("Que é só por precaução e ela pode usar Mel2020 se ligar as duas etapas, que resolvem tudo sozinhas", "That it's just a precaution and she can use Mel2020 if she turns on two-step, which solves everything by itself"), 5, L("Duas etapas ajudam muito, mas não salvam senha fraca repetida em serviços que não têm duas etapas.", "Two-step helps a lot, but it doesn't save a weak password reused on services without two-step."))]},
  {"tema": L("O recado final", "The final note"), "dimensao": "justificativa",
   "enunciado": L("Fim do dia. A Jaci pede ao Seu Tonho um recado curto para colar no mural do telecentro, para quem for se inscrever na feira. Qual recado ele escreve?", "End of the day. Jaci asks Seu Tonho for a short note for the telecentre board, for anyone registering for the fair. Which note does he write?"),
   "opcoes": [
     op(L("“Inscrição só em igara.gov.br, de graça. Ninguém da prefeitura pede Pix nem código. Guarde o comprovante numa pasta com nome. Na dúvida, venha ao telecentro.”", "“Registration only at igara.gov.br, free. Nobody from the city hall asks for Pix or codes. Keep the receipt in a named folder. When in doubt, come to the telecentre.”"), 10, L("Isso: canal oficial, o sinal de golpe, o cuidado com o arquivo e onde pedir ajuda, em quatro frases.", "Right: the official channel, the scam sign, file care and where to get help, in four sentences.")),
     op(L("“Cuidado com a internet: está cheia de golpe. Se puder, peça para um parente fazer a inscrição por você.”", "“Be careful on the internet: it's full of scams. If you can, ask a relative to register for you.”"), 2, L("Assusta e tira a autonomia, sem ensinar a reconhecer nada.", "It scares people and takes away their autonomy, without teaching them to recognise anything.")),
     op(L("“Pesquise ‘feira Igará’ e entre no primeiro resultado, que é o mais confiável, e preencha tudo com calma.”", "“Search ‘Igará fair’ and open the first result, which is the most trustworthy, and fill everything in calmly.”"), 0, L("O primeiro resultado era justamente o anúncio do site que cobra taxa.", "The first result was precisely the ad for the site charging a fee."))]},
]

for k, d in enumerate(DECISOES):
    if "opcoes" in d:
        d["opcoes"] = girar(k, d["opcoes"])

PROJETO = {
  "id": "projeto-final", "minimo": 80,
  "titulo": L("Um dia digital em Igará", "A digital day in Igará"),
  "cenario": L("Abriram as inscrições da Feira de Artesanato de Igará, e a Dona Cida quer uma barraca para vender os doces dela. O Seu Tonho, agora monitor voluntário do telecentro, vai ajudar do começo ao fim, num dia só: achar a informação no lugar certo, guardar o comprovante, mandar o e-mail, desviar dos golpes que aparecem no caminho e proteger a conta dela. A Jaci acompanha e, no fim, dá o parecer.",
               "Registrations for the Igará Craft Fair are open, and Dona Cida wants a stall to sell her sweets. Seu Tonho, now a volunteer monitor at the telecentre, will help from start to finish, in a single day: find the information in the right place, store the receipt, send the email, dodge the scams that turn up on the way and protect her account. Jaci follows along and, at the end, gives her assessment."),
  "como": L("São dez passos: quatro laboratórios nos aparelhos e seis decisões. A nota, de 0 a 100, mede se você entendeu o caso, fez nos aparelhos, levou o que aprendeu para situações novas e soube explicar. Passa com 80 **e** com os quatro laboratórios cumpridos: um erro grave não se compensa com outros acertos. Dá para refazer, e vale a melhor nota.",
            "There are ten steps: four labs on the devices and six decisions. The score, from 0 to 100, measures whether you understood the case, did it on the devices, took what you learned to new situations and could explain it. You pass with 80 **and** all four labs met: a serious mistake isn't offset by other right answers. You can redo it, and your best score counts."),
  "decisoes": DECISOES,
}

_tot = sum(d.get("pontos") or max(o["pontos"] for o in d["opcoes"]) for d in DECISOES)
assert _tot == 100, _tot
_dims = {}
for d in DECISOES:
    _dims[d["dimensao"]] = _dims.get(d["dimensao"], 0) + (d.get("pontos") or max(o["pontos"] for o in d["opcoes"]))
assert _dims == {"compreensao": 20, "aplicacao": 30, "transferencia": 30, "justificativa": 20}, _dims
