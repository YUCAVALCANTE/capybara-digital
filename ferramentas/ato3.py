"""Ato 3 · Investigar: mundos 7 (Cloud), 8 (Identity) e 9 (Services)."""
from conteudo import *

M = []

# perfil do Seu Tonho, usado nos laboratórios de senha: é o que um golpista tentaria primeiro
PERFIL_TONHO = {"nome": "Antonio", "apelido": "Tonho", "ano": "1958", "bicho": "Pipoca", "cidade": "Igara"}
VAZADAS = ["123456", "senha123", "igara2024", "brasil2026", "Pipoca2020", "tonho1958", "qwerty123"]

# ======================= Mundo 7 · Cloud =======================
M.append(missao("m07a", 7, L("A foto que sumiu dos dois celulares", "The photo that vanished from both phones"), "capybara",
  L("A Dona Rita, vizinha do Seu Tonho, apagou umas fotos do celular para liberar espaço. No dia seguinte, as mesmas fotos tinham sumido do tablet da neta. “Mas eu só apaguei no meu!”, ela disse. A Capybara puxou uma cadeira: antes de qualquer botão, vamos entender o que é essa tal de nuvem e por que ela apagou nos dois lugares.",
    "Dona Rita, Seu Tonho's neighbour, deleted some photos from her phone to free up space. The next day the same photos had vanished from her granddaughter's tablet. “But I only deleted them on mine!”, she said. Capybara pulled up a chair: before any button, let's understand what this cloud thing is and why it deleted in both places."),
  L("A **nuvem** não fica no céu: é o computador de uma empresa, num prédio cheio de máquinas, que guarda seus arquivos pela internet. Você entra com a sua conta de qualquer aparelho e vê as mesmas coisas.\n"
    "- **Sincronizar** é manter tudo **igual** em todos os aparelhos ligados à conta. Mudou num, muda em todos. **Apagou num, apaga em todos.** Por isso sincronizar não é cópia de segurança.\n"
    "- **Cópia de segurança** (backup) é uma **cópia extra** guardada à parte, para recuperar quando algo se perde, estraga ou é roubado. No celular, ligue o backup das fotos e das conversas (o WhatsApp tem o próprio).\n"
    "- Quase todo serviço de nuvem guarda o que foi apagado numa **lixeira** por uns dias (muitos usam 30) e guarda **versões antigas** dos documentos.\n"
    "- O espaço grátis acaba. Antes de apagar para liberar espaço, pergunte: isso está guardado em outro lugar?",
    "The **cloud** isn't in the sky: it's a company's computer, in a building full of machines, that keeps your files over the internet. You sign in with your account from any device and see the same things.\n"
    "- **Syncing** keeps everything **the same** on every device linked to the account. Change it on one, it changes on all. **Delete it on one, it's deleted on all.** That's why syncing isn't a backup.\n"
    "- A **backup** is an **extra copy** kept separately, to recover things when they're lost, broken or stolen. On a phone, turn on photo and chat backup (WhatsApp has its own).\n"
    "- Almost every cloud service keeps deleted things in a **bin** for some days (many use 30) and keeps **older versions** of documents.\n"
    "- Free space runs out. Before deleting to free space, ask: is this kept somewhere else?"),
  [termo(L("Nuvem", "Cloud"), L("Computadores de uma empresa que guardam seus arquivos pela internet.", "A company's computers that keep your files over the internet.")),
   termo(L("Sincronizar", "Sync"), L("Deixar tudo igual em todos os aparelhos da conta, inclusive o que foi apagado.", "Keep everything the same on all the account's devices, including what was deleted.")),
   termo(L("Cópia de segurança", "Backup"), L("Cópia extra guardada à parte, para recuperar o que se perdeu.", "An extra copy kept separately, to recover what was lost."))],
  [classificar(L("A Dona Rita contou o que aconteceu. Cada situação é sincronização ou cópia de segurança?", "Dona Rita told what happened. Is each situation syncing or a backup?"),
     [("sinc", L("Sincronização (igual em todos)", "Syncing (the same everywhere)")), ("copia", L("Cópia de segurança (cópia extra)", "Backup (extra copy)"))],
     [(L("Apagou a foto no celular e ela sumiu do tablet da neta", "Deleted the photo on the phone and it vanished from the granddaughter's tablet"), "sinc"),
      (L("Trocou de celular e as conversas voltaram com a cópia de ontem", "Changed phones and the chats came back with yesterday's copy"), "copia"),
      (L("Editou a lista de compras no computador e ela apareceu mudada no celular", "Edited the shopping list on the computer and it showed up changed on the phone"), "sinc"),
      (L("Guardou as fotos de 2025 num pen drive na gaveta, além da nuvem", "Kept the 2025 photos on a pen drive in a drawer, as well as the cloud"), "copia")],
     L("O que muda junto em todos os aparelhos é **sincronização**: ótimo para ter tudo à mão, perigoso na hora de apagar. A **cópia de segurança** fica à parte, e por isso salva o dia quando algo some, estraga ou é roubado. O pen drive na gaveta é uma cópia em **outro lugar**, que não depende da conta.",
       "What changes together on every device is **syncing**: great for having everything at hand, risky when deleting. A **backup** is kept apart, which is why it saves the day when something vanishes, breaks or is stolen. The pen drive in the drawer is a copy in **another place**, one that doesn't depend on the account."),
     [L("Pergunte: se eu apagar num lugar, isso some do outro?", "Ask: if I delete it in one place, does it vanish from the other?"), L("Sumiu junto = sincronização. Sobreviveu = cópia.", "Vanished together = syncing. Survived = backup.")]),
   lab(L("Ligue a cópia de segurança e recupere a planilha de receitas de ontem", "Turn on the backup and recover yesterday's recipe spreadsheet"),
     "nuvem",
     {"aparelhos": [L("Celular da Dona Rita", "Dona Rita's phone"), L("Tablet da neta", "Granddaughter's tablet")],
      "arquivos": [
        {"id": "fotos", "nome": L("Fotos da família 2026", "Family photos 2026"), "pessoas": [], "link": {"acesso": "restrito", "papel": "leitor"}},
        {"id": "receitas", "nome": "receitas-da-vo.xlsx", "pessoas": [{"email": "ana.neta@correio.igara.net", "papel": "editor"}], "link": {"acesso": "restrito", "papel": "leitor"},
         "versoes": [{"id": "v3", "data": L("hoje, 08:10", "today, 08:10"), "autor": L("Tablet da neta", "Granddaughter's tablet"), "desc": L("planilha quase vazia (apagou sem querer)", "spreadsheet nearly empty (deleted by accident)")},
                     {"id": "v2", "data": L("ontem, 19:40", "yesterday, 7:40 pm"), "autor": "Dona Rita", "desc": L("42 receitas", "42 recipes")},
                     {"id": "v1", "data": L("semana passada", "last week"), "autor": "Dona Rita", "desc": L("38 receitas", "38 recipes")}], "atual": "v3"}]},
     [meta(L("Ligar a **cópia de segurança automática** do celular", "Turn on the phone's **automatic backup**"), ["backup"]),
      meta(L("Restaurar a versão de **ontem** da planilha de receitas (a das 42 receitas)", "Restore **yesterday's** version of the recipe spreadsheet (the one with 42 recipes)"), ["versao", "receitas", "v2"]),
      meta(L("Manter as **Fotos da família** na nuvem (nada de apagar para liberar espaço)", "Keep the **Family photos** in the cloud (no deleting to free space)"), ["existe", "fotos"])],
     [{"a": "backup", "v": True}, {"a": "abrir", "id": "receitas"}, {"a": "versao", "id": "receitas", "v": "v2"}, {"a": "fechar"}],
     L("A neta apagou as receitas no tablet e a sincronização levou o estrago para o celular da avó. Como a nuvem guarda **versões**, dá para voltar à de ontem, com as 42 receitas. E com a **cópia de segurança** ligada, o próximo susto tem saída. Apagar as fotos para liberar espaço apagaria também no tablet.",
       "The granddaughter deleted the recipes on the tablet and syncing carried the damage to grandma's phone. Since the cloud keeps **versions**, you can go back to yesterday's, with the 42 recipes. And with **backup** on, the next scare has a way out. Deleting the photos to free space would delete them on the tablet too."),
     [L("O interruptor da cópia de segurança fica no alto da tela da nuvem.", "The backup switch is at the top of the cloud screen."), L("Em receitas-da-vo, toque em Compartilhar e abra o histórico de versões: restaure a de ontem, com 42 receitas.", "On receitas-da-vo, tap Share and open the version history: restore yesterday's, with 42 recipes.")],
     permite=["backup", "apagar"])],
  escolha(L("O celular do Seu Tonho avisa: “armazenamento cheio”. As fotos dele estão sincronizadas com a nuvem. Qual é o jeito seguro de liberar espaço?", "Seu Tonho's phone warns: “storage full”. His photos are synced with the cloud. What's the safe way to free up space?"),
     [(L("Apagar as fotos pela nuvem, porque assim some de tudo de uma vez e sobra muito espaço livre", "Delete the photos through the cloud, because that clears them from everything at once and frees lots of space"), False, L("Apagar pela nuvem apaga em todos os aparelhos: as fotos acabam.", "Deleting through the cloud deletes on every device: the photos are gone.")),
      (L("Usar a opção de liberar espaço do aparelho, que tira só a cópia local e deixa a foto na nuvem", "Use the device's free-up-space option, which removes only the local copy and keeps the photo in the cloud"), True, L("Isso: a foto continua guardada na nuvem e some só do aparelho.", "Right: the photo stays in the cloud and leaves only the device.")),
      (L("Desligar a internet e apagar as fotos do celular com calma, uma por uma, antes de ligar de novo", "Turn off the internet and delete the photos from the phone calmly, one by one, before reconnecting"), False, L("Quando a internet voltar, a sincronização apaga na nuvem também.", "When the internet returns, syncing deletes them in the cloud too."))],
     L("Com sincronização, apagar é apagar em tudo. A saída é a opção do próprio serviço que **libera espaço no aparelho** (a foto fica só na nuvem e baixa quando você abre), ou mover para uma cópia à parte antes de apagar.",
       "With syncing, deleting means deleting everywhere. The way out is the service's own option that **frees space on the device** (the photo stays only in the cloud and downloads when you open it), or moving things to a separate copy before deleting."),
     [L("Se apagar num lugar, o que acontece nos outros?", "If you delete in one place, what happens in the others?"), L("Procure a opção que tira só do aparelho.", "Look for the option that removes it only from the device.")]),
  L("Sincronizar deixa **igual em todo lugar**, inclusive o que se apaga. Cópia de segurança é uma **cópia à parte**. E a nuvem guarda **versões** e **lixeira** por um tempo.", "Syncing makes things **the same everywhere**, including what gets deleted. A backup is a **separate copy**. And the cloud keeps **versions** and a **bin** for a while."),
  [escolha(L("O que é a nuvem, de verdade?", "What is the cloud, really?"),
     [(L("Uma memória extra que vem dentro do celular e não precisa de internet para funcionar", "Extra memory that comes inside the phone and doesn't need the internet to work"), False, L("Isso é o armazenamento do próprio aparelho.", "That's the device's own storage.")),
      (L("Computadores de uma empresa que guardam seus arquivos pela internet", "A company's computers that keep your files over the internet"), True, L("Isso: é o computador de outra pessoa, acessado pela sua conta.", "Right: it's someone else's computer, reached through your account.")),
      (L("Um tipo de antivírus que protege as fotos contra qualquer perda ou apagamento", "A kind of antivirus that protects photos against any loss or deletion"), False, L("A nuvem não impede apagar: ela sincroniza o apagamento.", "The cloud doesn't stop deletion: it syncs it."))],
     L("A nuvem é o computador de uma empresa, que você usa pela internet com a sua conta.", "The cloud is a company's computer, which you use over the internet with your account."),
     [L("Onde ficam guardados os arquivos?", "Where are the files kept?"), L("Num prédio de outra empresa.", "In another company's building.")])],
  resumo=L("Fotos apagadas num celular somem do tablet da neta: o que é a nuvem?", "Photos deleted on one phone vanish from the granddaughter's tablet: what is the cloud?")))

M.append(missao("m07b", 7, L("Quem pode mexer na ata?", "Who can touch the minutes?"), "jaci",
  L("A Jaci escreveu a ata da reunião da associação de moradores e guardou na Nuvem Igará. A secretária, a Dona Ana, precisa corrigir os nomes. O Seu Tonho só quer ler e deixar um comentário sobre a ponte. E o link, que hoje qualquer um abre, foi parar no grupo do bairro inteiro. Vamos dar a cada um só o que precisa.",
    "Jaci wrote the minutes of the residents' association meeting and saved them in Igará Cloud. The secretary, Dona Ana, needs to fix the names. Seu Tonho only wants to read and leave a comment about the bridge. And the link, which anyone can open today, ended up in the whole neighbourhood's group. Let's give each person only what they need."),
  L("Ao compartilhar um arquivo na nuvem, você escolhe **quem** entra e **o que** cada um pode fazer:\n"
    "- **Leitor** só vê (e às vezes baixa). Bom para quem precisa consultar.\n"
    "- **Comentador** vê e deixa comentários, sem mudar o texto.\n"
    "- **Editor** muda, apaga e pode até compartilhar com outros. Dê só a quem você confia para mexer.\n"
    "E tem o **acesso geral pelo link**:\n"
    "- **Restrito**: só abre quem foi adicionado pelo e-mail.\n"
    "- **Qualquer pessoa com o link**: quem receber o link abre, mesmo sem ser convidado. Links são encaminhados, vão parar em grupos e ficam anos guardados em conversas.\n"
    "Regra de bolso: o **mínimo de acesso** que resolve a tarefa.",
    "When sharing a file in the cloud, you choose **who** gets in and **what** each person can do:\n"
    "- **Viewer** can only see (and sometimes download). Good for people who need to look things up.\n"
    "- **Commenter** sees and leaves comments, without changing the text.\n"
    "- **Editor** changes, deletes and can even share with others. Give it only to people you trust to make changes.\n"
    "And there's **general access by link**:\n"
    "- **Restricted**: only people added by email can open it.\n"
    "- **Anyone with the link**: whoever gets the link opens it, even without an invite. Links get forwarded, end up in groups and sit in chats for years.\n"
    "Rule of thumb: the **least access** that gets the job done."),
  [termo(L("Leitor, comentador, editor", "Viewer, commenter, editor"), L("Os papéis: só ver; ver e comentar; mudar e apagar.", "The roles: only see; see and comment; change and delete.")),
   termo(L("Acesso pelo link", "Link access"), L("Restrito (só convidados) ou qualquer pessoa que receber o link.", "Restricted (invitees only) or anyone who gets the link."))],
  [classificar(L("Que papel cada pessoa deve ter na ata?", "What role should each person have on the minutes?"),
     [("leitor", L("Leitor", "Viewer")), ("comentador", L("Comentador", "Commenter")), ("editor", L("Editor", "Editor"))],
     [(L("A secretária, que precisa corrigir os nomes dos presentes", "The secretary, who needs to fix the names of those present"), "editor"),
      (L("O Seu Tonho, que quer sugerir uma mudança sobre a ponte", "Seu Tonho, who wants to suggest a change about the bridge"), "comentador"),
      (L("O vereador, que só vai consultar o que foi decidido", "The councillor, who will only look up what was decided"), "leitor"),
      (L("A tesoureira, que vai conferir as contas e apontar dúvidas no texto", "The treasurer, who will check the accounts and point out questions in the text"), "comentador")],
     L("Quem precisa **mudar** o texto é editor; quem quer **sugerir** ou apontar dúvidas é comentador; quem só **consulta** é leitor. Assim, um clique errado de quem só ia ler não apaga a ata.",
       "Whoever needs to **change** the text is an editor; whoever wants to **suggest** or raise questions is a commenter; whoever only **looks things up** is a viewer. That way a wrong click by someone who was only reading doesn't wipe the minutes."),
     [L("Pergunte para cada um: essa pessoa precisa mudar o texto?", "Ask for each one: does this person need to change the text?"), L("Sugerir e apontar dúvida é comentar, não editar.", "Suggesting and raising questions is commenting, not editing.")]),
   lab(L("Compartilhe a ata com o papel certo para cada um e feche o link", "Share the minutes with the right role for each person and close the link"),
     "nuvem",
     {"arquivos": [{"id": "ata", "nome": "ata-reuniao-dezembro.docx", "pessoas": [], "link": {"acesso": "qualquer", "papel": "editor"},
                    "aviso": L("Hoje qualquer pessoa com o link pode EDITAR esta ata, e o link já está no grupo do bairro.", "Right now anyone with the link can EDIT these minutes, and the link is already in the neighbourhood group.")}]},
     [meta(L("Dona Ana (**ana.secretaria@correio.igara.net**) como **editora**", "Dona Ana (**ana.secretaria@correio.igara.net**) as **editor**"), ["papel", "ata", "ana.secretaria@correio.igara.net", "editor"]),
      meta(L("Seu Tonho (**tonho.silva@correio.igara.net**) como **comentador**", "Seu Tonho (**tonho.silva@correio.igara.net**) as **commenter**"), ["papel", "ata", "tonho.silva@correio.igara.net", "comentador"]),
      meta(L("Acesso pelo link **restrito**: só quem foi adicionado", "Link access **restricted**: only people added"), ["link", "ata", "restrito"])],
     [{"a": "abrir", "id": "ata"}, {"a": "convidar", "id": "ata", "email": "ana.secretaria@correio.igara.net", "papel": "editor"},
      {"a": "convidar", "id": "ata", "email": "tonho.silva@correio.igara.net", "papel": "comentador"}, {"a": "link", "id": "ata", "acesso": "restrito"}],
     L("Agora cada um tem o mínimo que precisa: a secretária edita, o Seu Tonho comenta, e o link que estava no grupo do bairro parou de abrir para quem não foi convidado. Restringir o link **depois** de espalhado é o jeito de desfazer o vazamento.",
       "Now everyone has the least they need: the secretary edits, Seu Tonho comments, and the link that was in the neighbourhood group stopped opening for people who weren't invited. Restricting the link **after** it spread is how you undo the leak."),
     [L("Toque em Compartilhar na ata. Adicione cada e-mail escolhendo o papel antes de convidar.", "Tap Share on the minutes. Add each email, choosing the role before inviting."), L("Em Acesso geral pelo link, troque Qualquer pessoa com o link por Restrito.", "Under General access by link, change Anyone with the link to Restricted.")])],
  escolha(L("A Dona Rita quer mandar o álbum do aniversário para a família toda ver, mas não quer que ninguém apague fotos. Como compartilhar?", "Dona Rita wants to send the birthday album for the whole family to see, but doesn't want anyone deleting photos. How should she share it?"),
     [(L("Como editor para todos, porque assim ninguém precisa pedir permissão para nada depois", "As editor for everyone, so nobody has to ask permission for anything later"), False, L("Editor pode apagar: é justamente o que ela não quer.", "Editors can delete: exactly what she doesn't want.")),
      (L("Como leitor, para cada parente, pelo e-mail", "As viewer, for each relative, by email"), True, L("Isso: veem tudo e não apagam nada.", "Right: they see everything and delete nothing.")),
      (L("Com o link aberto para qualquer pessoa como editor, mandado no grupo da família", "With the link open to anyone as editor, sent in the family group"), False, L("Qualquer um com o link apagaria, inclusive quem nem é da família.", "Anyone with the link could delete, even people who aren't family."))],
     L("Ver sem apagar é **leitor**. Pelo e-mail, só a família entra; se for usar link, que seja de leitor.", "Seeing without deleting is **viewer**. By email, only family gets in; if using a link, make it a viewer link."),
     [L("Qual papel vê, mas não mexe?", "Which role sees but doesn't touch?"), L("O de leitor.", "The viewer one.")]),
  L("Dê a cada pessoa o **mínimo de acesso** que resolve: leitor vê, comentador sugere, editor muda. Link aberto vai para onde ninguém controla.", "Give each person the **least access** that does the job: viewer sees, commenter suggests, editor changes. An open link goes where nobody controls it."),
  [escolha(L("Qual destes papéis pode apagar o arquivo compartilhado?", "Which of these roles can delete the shared file?"),
     [(L("Comentador, porque ele já consegue escrever no documento", "Commenter, because they can already write in the document"), False, L("Comentário fica à parte: o texto não muda.", "Comments stay separate: the text doesn't change.")),
      (L("Leitor, desde que tenha recebido o link pelo e-mail", "Viewer, as long as they got the link by email"), False, L("Leitor só vê.", "Viewers only see.")),
      (L("Editor", "Editor"), True, L("Isso: editor muda e apaga.", "Right: editors change and delete."))],
     L("Só o editor muda e apaga.", "Only editors change and delete."),
     [L("Quem tem mais poder?", "Who has the most power?"), L("O que edita.", "The one who edits.")])],
  resumo=L("A ata da associação está aberta para qualquer um editar.", "The association's minutes are open for anyone to edit.")))

M.append(missao("m07c", 7, L("A lista com os CPFs", "The list with the ID numbers"), "jaci",
  L("A planilha do mutirão de vacinação tem nome, CPF, telefone e endereço de 120 moradores. Alguém compartilhou com “qualquer pessoa com o link”, e hoje cedo um e-mail desconhecido apareceu como editor e apagou metade das linhas. A Jaci respirou fundo: dados pessoais vazados são problema de verdade. Vamos fechar a porta, tirar quem não devia estar ali e recuperar o que sumiu.",
    "The vaccination drive spreadsheet has the name, CPF (ID number), phone and address of 120 residents. Someone shared it with “anyone with the link”, and early today an unknown email showed up as editor and deleted half the rows. Jaci took a deep breath: leaked personal data is a real problem. Let's shut the door, remove whoever shouldn't be there and recover what vanished."),
  L("Nome com CPF, telefone e endereço é **dado pessoal**: com ele, golpistas abrem crediário, fazem empréstimo e montam golpes convincentes (“falo do posto, confirme seu CPF…”). A **LGPD** (Lei Geral de Proteção de Dados, de 2018) diz que quem junta dados de outras pessoas precisa guardar com cuidado e usar só para o que foi combinado.\n"
    "Quando um compartilhamento vaza:\n"
    "- **Feche o link**: de “qualquer pessoa” para **restrito**.\n"
    "- **Tire** quem não devia ter acesso e reveja quem é **editor**.\n"
    "- **Restaure** a versão anterior ao estrago, pelo histórico de versões.\n"
    "- Avise os responsáveis. Se o vazamento puder causar risco ou dano às pessoas, a organização responsável pelos dados deve comunicar a ANPD (a autoridade da LGPD) e os afetados.\n"
    "Melhor ainda: não junte o que não precisa. Para chamar para a vacina, nome e telefone bastam.",
    "A name with CPF, phone and address is **personal data**: with it, scammers open store credit, take out loans and set up convincing scams (“this is the clinic, confirm your CPF…”). Brazil's **LGPD** (General Data Protection Law, from 2018) says whoever collects other people's data must keep it carefully and use it only for what was agreed.\n"
    "When a share leaks:\n"
    "- **Close the link**: from “anyone” to **restricted**.\n"
    "- **Remove** whoever shouldn't have access and review who is an **editor**.\n"
    "- **Restore** the version from before the damage, through the version history.\n"
    "- Tell those in charge. If the leak could cause risk or harm to people, the organisation responsible for the data must notify the ANPD (the LGPD authority) and those affected.\n"
    "Better still: don't collect what you don't need. To call people for a vaccine, name and phone are enough."),
  [termo(L("Dado pessoal", "Personal data"), L("Informação que identifica uma pessoa: nome, CPF, telefone, endereço, foto.", "Information that identifies a person: name, CPF, phone, address, photo.")),
   termo(L("LGPD", "LGPD"), L("Lei Geral de Proteção de Dados: quem guarda dados de outras pessoas tem de cuidar deles.", "Brazil's General Data Protection Law: whoever keeps other people's data must look after it.")),
   termo(L("Histórico de versões", "Version history"), L("Lista das versões antigas do arquivo, que dá para restaurar.", "The list of the file's older versions, which can be restored."))],
  [ordenar(L("A planilha vazou. Em que ordem a Jaci deve agir?", "The spreadsheet leaked. In what order should Jaci act?"),
     [L("Trocar o link de “qualquer pessoa” para restrito", "Switch the link from “anyone” to restricted"),
      L("Tirar o e-mail desconhecido e rever quem é editor", "Remove the unknown email and review who is an editor"),
      L("Restaurar a versão de antes das linhas apagadas", "Restore the version from before the rows were deleted"),
      L("Avisar a coordenação do mutirão sobre o vazamento", "Tell the drive's coordinators about the leak")],
     L("Primeiro se **estanca**: fechar o link impede que mais gente abra. Depois se tira quem entrou e se recupera o conteúdo. Por fim, quem é responsável pelos dados precisa saber, porque cabe a ele avisar os moradores e, se for o caso, a ANPD.",
       "First you **stop the bleeding**: closing the link stops more people opening it. Then you remove whoever got in and recover the content. Finally, whoever is responsible for the data needs to know, because it's up to them to tell residents and, if needed, the ANPD."),
     [L("O que impede o estrago de aumentar enquanto você arruma o resto?", "What stops the damage growing while you fix the rest?"), L("Fechar o link vem antes de tudo.", "Closing the link comes before everything.")]),
   lab(L("Feche a planilha vazada, tire quem invadiu e recupere as linhas apagadas", "Lock down the leaked spreadsheet, remove the intruder and recover the deleted rows"),
     "nuvem",
     {"arquivos": [{"id": "mutirao", "nome": "mutirao-vacina-moradores.xlsx", "link": {"acesso": "qualquer", "papel": "editor"},
                    "aviso": L("Esta planilha tem nome, CPF, telefone e endereço de 120 moradores.", "This spreadsheet has the name, CPF, phone and address of 120 residents."),
                    "pessoas": [{"email": "jaci.biblioteca@correio.igara.net", "papel": "editor", "nota": L("coordenadora", "coordinator")},
                                {"email": "posto.ribeirinha@saude.igara.gov.br", "papel": "editor", "nota": L("posto de saúde, só consulta", "health post, only looks things up")},
                                {"email": "cadastro.premio2026@mailrapido.exemplo", "papel": "editor", "nota": L("ninguém conhece", "nobody knows them")}],
                    "versoes": [{"id": "v9", "data": L("hoje, 06:12", "today, 6:12 am"), "autor": "cadastro.premio2026@mailrapido.exemplo", "desc": L("61 linhas apagadas", "61 rows deleted")},
                                {"id": "v8", "data": L("ontem, 17:30", "yesterday, 5:30 pm"), "autor": "Jaci", "desc": L("120 moradores", "120 residents")}], "atual": "v9"}]},
     [meta(L("Link **restrito**", "Link **restricted**"), ["link", "mutirao", "restrito"]),
      meta(L("Tirar o e-mail desconhecido (**mailrapido.exemplo**)", "Remove the unknown email (**mailrapido.exemplo**)"), ["semAcesso", "mutirao", "cadastro.premio2026@mailrapido.exemplo"]),
      meta(L("O posto de saúde só consulta: deixar como **leitor**", "The health post only looks things up: make it **viewer**"), ["papel", "mutirao", "posto.ribeirinha@saude.igara.gov.br", "leitor"]),
      meta(L("Só a Jaci como **editora**", "Only Jaci as **editor**"), ["editoresSo", "mutirao", ["jaci.biblioteca@correio.igara.net"]]),
      meta(L("Restaurar a versão de **ontem**, com os 120 moradores", "Restore **yesterday's** version, with the 120 residents"), ["versao", "mutirao", "v8"])],
     [{"a": "abrir", "id": "mutirao"}, {"a": "link", "id": "mutirao", "acesso": "restrito"}, {"a": "remover", "id": "mutirao", "email": "cadastro.premio2026@mailrapido.exemplo"},
      {"a": "papel", "id": "mutirao", "email": "posto.ribeirinha@saude.igara.gov.br", "papel": "leitor"}, {"a": "versao", "id": "mutirao", "v": "v8"}],
     L("Com o link restrito, o endereço que circulou parou de abrir. O invasor saiu, o posto continua vendo o que precisa sem poder apagar, e a versão de ontem trouxe as 120 linhas de volta. Falta o passo de fora da tela: avisar a coordenação, porque dados de moradores foram expostos.",
       "With the link restricted, the address that went around stopped opening. The intruder is out, the health post still sees what it needs without being able to delete, and yesterday's version brought the 120 rows back. The off-screen step remains: tell the coordinators, because residents' data was exposed."),
     [L("Comece pelo acesso geral pelo link: restrito.", "Start with general access by link: restricted."), L("Remova o e-mail do mailrapido.exemplo, troque o posto para leitor e, no histórico de versões, restaure a de ontem.", "Remove the mailrapido.exemplo email, switch the health post to viewer and, in the version history, restore yesterday's.")])],
  escolha(L("A escola pede, por um formulário on-line, o CPF dos pais para “cadastrar no grupo de avisos”. O que faz sentido perguntar?", "The school asks, through an online form, for parents' CPF to “register in the notices group”. What makes sense to ask?"),
     [(L("Para que o CPF é necessário, se para mandar avisos o nome e o telefone bastam", "What the CPF is needed for, if name and phone are enough to send notices"), True, L("Isso: a LGPD pede usar só os dados necessários para a finalidade.", "Right: the LGPD asks for using only the data needed for the purpose.")),
      (L("Nada: se a escola pediu, preencher tudo é obrigação e não há risco nenhum nisso", "Nothing: if the school asked, filling in everything is mandatory and there's no risk at all"), False, L("Dado demais guardado é dado demais para vazar.", "Too much data kept is too much data to leak.")),
      (L("Se dá para mandar o CPF também pelo grupo, para agilizar o cadastro de todo mundo", "Whether the CPF can be sent in the group as well, to speed up everyone's registration"), False, L("Mandar no grupo expõe o CPF para todos os membros.", "Sending it in the group exposes the CPF to every member."))],
     L("Pela LGPD, dado pessoal é coletado para uma **finalidade** e na medida dela. Perguntar “para que precisa?” é um direito, e muitas vezes o CPF não é necessário.",
       "Under the LGPD, personal data is collected for a **purpose** and only as much as it needs. Asking “what do you need it for?” is a right, and often the CPF isn't needed."),
     [L("Para mandar um aviso, o que é preciso de verdade?", "To send a notice, what's really needed?"), L("Pergunte a finalidade.", "Ask about the purpose.")]),
  L("Vazou? **Feche o link, tire quem não devia, restaure a versão e avise.** E não guarde dado pessoal que a tarefa não precisa.", "Leaked? **Close the link, remove whoever shouldn't be there, restore the version and tell people.** And don't keep personal data the task doesn't need."),
  [escolha(L("Qual destas informações é dado pessoal?", "Which of these is personal data?"),
     [(L("O horário de funcionamento do posto de saúde do bairro", "The neighbourhood health post's opening hours"), False, L("Isso é informação pública de um serviço.", "That's public information about a service.")),
      (L("O CPF e o telefone de um morador", "A resident's CPF and phone"), True, L("Isso: identificam uma pessoa.", "Right: they identify a person.")),
      (L("A quantidade de vacinas que chegou ao posto nesta semana", "The number of vaccines that reached the post this week"), False, L("É um número do serviço, não identifica ninguém.", "It's a service figure, it identifies no one."))],
     L("Dado pessoal identifica alguém: nome, CPF, telefone, endereço, foto.", "Personal data identifies someone: name, CPF, phone, address, photo."),
     [L("Isso aponta para uma pessoa específica?", "Does this point to a specific person?"), L("CPF é de uma pessoa só.", "A CPF belongs to one person.")])],
  resumo=L("A planilha da vacinação, com CPFs, vazou por um link aberto.", "The vaccination spreadsheet, with CPFs, leaked through an open link.")))

# ======================= Mundo 8 · Identity =======================
M.append(missao("m08a", 8, L("Uma senha que ninguém adivinha", "A password nobody can guess"), "capybara",
  L("Chegou um e-mail de verdade do Correio Igará: a senha do Seu Tonho apareceu num vazamento de dados de outro site. Ele usa “Pipoca2020” em quase tudo, o nome da cachorra e o ano em que ela chegou. “Mas tem letra maiúscula e número!”, defendeu. A Capybara sorriu devagar: vamos fazer uma senha forte de verdade, daquelas que dá para lembrar.",
    "A genuine email came from Correio Igará: Seu Tonho's password showed up in a data leak from another site. He uses “Pipoca2020” for almost everything, his dog's name and the year she arrived. “But it has a capital letter and a number!”, he argued. Capybara smiled slowly: let's make a truly strong password, one you can actually remember."),
  L("Golpistas não ficam chutando uma por uma: usam programas que testam **milhões** de combinações por segundo, começando pelas **senhas que já vazaram** e por dados pessoais (nome, apelido, ano, bicho, time, cidade).\n"
    "A recomendação atual do NIST, o instituto americano que serve de referência no mundo (norma SP 800-63B-4, de 2025):\n"
    "- **Comprimento** vale mais que símbolo. Senha usada sozinha: **15 caracteres ou mais**. Uma **frase-senha** com 4 ou 5 palavras soltas é longa e fácil de lembrar: “jabuti pandeiro chuva no telhado”.\n"
    "- Os sites **não** deveriam obrigar símbolo nem troca a cada 90 dias. Troque quando houver suspeita ou vazamento.\n"
    "- **Uma senha diferente para cada conta.** Se um site vaza, os outros não caem junto.\n"
    "- Nada de dado pessoal, sequência (123456, qwerty) ou senha da lista de vazadas.\n"
    "- Um **gerenciador de senhas** (o do celular ou um aplicativo) cria e lembra senhas diferentes para você. Aí só precisa decorar uma, bem forte.",
    "Scammers don't guess one by one: they use programs that test **millions** of combinations a second, starting with **already-leaked passwords** and personal data (name, nickname, year, pet, team, town).\n"
    "Current guidance from NIST, the US institute that's a worldwide reference (standard SP 800-63B-4, from 2025):\n"
    "- **Length** beats symbols. A password used on its own: **15 characters or more**. A **passphrase** of 4 or 5 loose words is long and easy to remember: “jabuti pandeiro chuva no telhado”.\n"
    "- Sites should **not** force symbols or a change every 90 days. Change it when there's suspicion or a leak.\n"
    "- **A different password for each account.** If one site leaks, the others don't fall with it.\n"
    "- No personal data, sequences (123456, qwerty) or passwords from leaked lists.\n"
    "- A **password manager** (the phone's own or an app) creates and remembers different passwords for you. Then you only need to memorise one, a very strong one."),
  [termo(L("Frase-senha", "Passphrase"), L("Senha feita de várias palavras soltas: longa e fácil de lembrar.", "A password made of several loose words: long and easy to remember.")),
   termo(L("Vazamento de dados", "Data leak"), L("Quando senhas e dados de um site caem na mão de criminosos.", "When a site's passwords and data fall into criminals' hands.")),
   termo(L("Gerenciador de senhas", "Password manager"), L("Programa que cria e guarda uma senha diferente para cada site.", "A program that creates and keeps a different password for each site."))],
  [classificar(L("O Seu Tonho listou ideias de senha. Quais aguentam um programa de golpista?", "Seu Tonho listed password ideas. Which can stand up to a scammer's program?"),
     [("forte", L("Forte", "Strong")), ("fraca", L("Fraca", "Weak"))],
     [(L("Pipoca2020", "Pipoca2020"), "fraca"), (L("jabuti pandeiro chuva no telhado", "jabuti pandeiro chuva no telhado"), "forte"),
      (L("Tonho@1958!", "Tonho@1958!"), "fraca"), (L("cadeira amarela come farofa de lua", "yellow chair eats moon farofa"), "forte"),
      (L("igara123456", "igara123456"), "fraca")],
     L("As fortes são **longas** e **sem nada de pessoal**: palavras que não combinam entre si. “Tonho@1958!” tem símbolo, maiúscula e número, e mesmo assim é fraca: é curta e feita de apelido e ano de nascimento, a primeira coisa que alguém tenta. “igara123456” junta cidade e sequência.",
       "The strong ones are **long** and **have nothing personal**: words that don't go together. “Tonho@1958!” has a symbol, a capital and a number, and it's still weak: it's short and made of a nickname and birth year, the first thing anyone tries. “igara123456” combines a town and a sequence."),
     [L("Pergunte: é longa? Tem algo que um vizinho saberia?", "Ask: is it long? Does it have anything a neighbour would know?"), L("Símbolo não salva senha curta e pessoal.", "A symbol doesn't save a short, personal password.")]),
   lab(L("Troque a senha vazada por uma frase-senha e ligue o gerenciador", "Replace the leaked password with a passphrase and turn on the manager"),
     "conta",
     {"servico": L("Correio Igará (simulado)", "Correio Igará (simulated)"), "senhaVazada": True, "perfil": PERFIL_TONHO, "vazadas": VAZADAS, "usadas": ["Pipoca2020", "tonho1958"]},
     [meta(L("Trocar a senha por uma **nova e forte** (15+ caracteres, nada pessoal, nada vazado)", "Change the password to a **new, strong** one (15+ characters, nothing personal, nothing leaked)"), ["senhaTrocada"]),
      meta(L("Ligar o **gerenciador de senhas** para as outras contas", "Turn on the **password manager** for the other accounts"), ["gerenciador"])],
     [{"a": "senha", "v": "jabuti pandeiro chuva no telhado", "repetir": "jabuti pandeiro chuva no telhado"}, {"a": "gerenciador", "v": True}],
     L("Uma frase como “jabuti pandeiro chuva no telhado” tem mais de 30 caracteres, nenhum dado do Seu Tonho e não está em lista nenhuma: um programa de golpista levaria séculos. O gerenciador cuida das outras contas, cada uma com a sua senha, e o “Pipoca2020” se aposenta de vez.",
       "A phrase like “jabuti pandeiro chuva no telhado” has over 30 characters, none of Seu Tonho's data and isn't on any list: a scammer's program would take centuries. The manager takes care of the other accounts, each with its own password, and “Pipoca2020” retires for good."),
     [L("Pense em 4 ou 5 palavras que não combinam, separadas por espaço. Nada de Tonho, Pipoca, 1958 ou Igará.", "Think of 4 or 5 words that don't go together, separated by spaces. No Tonho, Pipoca, 1958 or Igará."), L("Digite igual nos dois campos e troque. Depois ligue o interruptor do gerenciador.", "Type it the same in both fields and change it. Then flip the manager switch.")],
     permite=["gerenciador"])],
  escolha(L("O site da farmácia exige “uma letra maiúscula, um número e um símbolo”. A Dona Rita digitou “Rita2026!”. O que a Capybara diria?", "The pharmacy site demands “a capital letter, a number and a symbol”. Dona Rita typed “Rita2026!”. What would Capybara say?"),
     [(L("Está ótima: passou em todas as exigências do site, então é segura para qualquer conta", "It's great: it passed every one of the site's rules, so it's safe for any account"), False, L("Passar nas regras do site não a deixa longa nem impessoal.", "Passing the site's rules doesn't make it long or impersonal.")),
      (L("Que é curta e tem nome e ano; melhor uma frase longa e depois um símbolo no fim", "That it's short and has a name and year; better a long phrase with a symbol at the end"), True, L("Isso: comprimento e nada pessoal; o símbolo entra só para agradar o site.", "Right: length and nothing personal; the symbol goes in just to please the site.")),
      (L("Que seria melhor usar a mesma senha do banco, que ela já sabe de cor faz anos", "That it'd be better to use the same password as the bank, which she's known by heart for years"), False, L("Repetir senha faz um vazamento derrubar várias contas.", "Reusing passwords lets one leak bring down several accounts."))],
     L("Quando o site exige símbolo, use a frase longa e acrescente o que ele pede (“louro pescando melancia na ponte!”). O que protege é o comprimento e ser só daquela conta.",
       "When the site demands a symbol, use the long phrase and add what it asks for (“parrot fishing watermelon on the bridge!”). What protects is length and being for that account only."),
     [L("O que um vizinho adivinharia em “Rita2026!”?", "What would a neighbour guess in “Rita2026!”?"), L("Nome e ano: troque por frase longa.", "Name and year: swap for a long phrase.")]),
  L("Senha forte é **longa** (15 ou mais), **sem dado pessoal** e **diferente em cada conta**. Comprimento vale mais que símbolo; o gerenciador lembra por você.", "A strong password is **long** (15 or more), **has no personal data** and is **different for each account**. Length beats symbols; the manager remembers for you."),
  [escolha(L("Segundo a norma do NIST de 2025, o que deixa uma senha mais forte?", "According to NIST's 2025 standard, what makes a password stronger?"),
     [(L("Trocar a senha a cada 90 dias, mesmo sem nenhum sinal de vazamento", "Changing it every 90 days, even with no sign of a leak"), False, L("A norma pede trocar quando há suspeita, não por calendário.", "The standard says change it when there's suspicion, not by the calendar.")),
      (L("Ser longa e não estar em listas de senhas vazadas", "Being long and not on leaked-password lists"), True, L("Isso: comprimento e fora das listas.", "Right: length and off the lists.")),
      (L("Ter pelo menos um símbolo, uma maiúscula e um número em qualquer posição", "Having at least one symbol, one capital and one number anywhere"), False, L("A norma diz que sites não devem exigir isso.", "The standard says sites shouldn't require that."))],
     L("Comprimento e estar fora das listas de vazadas.", "Length and being off the leaked lists."),
     [L("O que pesa mais: tamanho ou símbolo?", "What weighs more: length or symbols?"), L("Tamanho.", "Length.")])],
  resumo=L("A senha “Pipoca2020” do Seu Tonho apareceu num vazamento.", "Seu Tonho's “Pipoca2020” password showed up in a leak.")))

M.append(missao("m08b", 8, L("O código que chegou por SMS", "The code that came by text"), "tonho",
  L("Às sete da manhã, o Seu Tonho recebeu um SMS com um código de seis números e, logo depois, uma mensagem: “Oi, sou da organização do sorteio da feira, te mandei um código por engano, pode me passar?”. Ele já ia responder quando lembrou da Jaci. Hoje vamos entender por que esse código vale tanto e ligar uma segunda tranca na conta.",
    "At seven in the morning, Seu Tonho got a text with a six-digit code and, right after, a message: “Hi, I'm from the fair's raffle team, I sent you a code by mistake, can you pass it on?”. He was about to reply when he remembered Jaci. Today we'll understand why that code is worth so much and add a second lock to the account."),
  L("A **verificação em duas etapas** pede, além da senha, uma prova de que é você mesmo. Quem descobre a senha ainda fica do lado de fora. Os tipos, do mais fraco para o mais forte:\n"
    "- **Código por SMS**: melhor que nada, mas o chip pode ser clonado ou transferido por golpistas.\n"
    "- **Aplicativo autenticador**: o código nasce no seu celular a cada 30 segundos, sem passar pela operadora.\n"
    "- **Chave de acesso** (passkey): o celular confirma que é você com o dedo ou o rosto. Ela **substitui a senha** e só funciona no site verdadeiro, então um site falso não consegue roubá-la.\n"
    "Duas regras de ouro:\n"
    "- **Código não se passa para ninguém**, nem para “a empresa”, “o banco” ou um parente. Quem pede o código está tentando entrar na sua conta: é o golpe do WhatsApp clonado.\n"
    "- Guarde os **códigos de recuperação** (servem uma vez cada, se você perder o celular) num lugar fora do celular: papel guardado com os documentos ou o gerenciador de senhas.\n"
    "No WhatsApp, a verificação em duas etapas é um **PIN** de seis números que você escolhe.",
    "**Two-step verification** asks, besides the password, for proof that it's really you. Whoever finds out the password is still locked out. The types, from weakest to strongest:\n"
    "- **SMS code**: better than nothing, but scammers can clone or port the SIM.\n"
    "- **Authenticator app**: the code is born on your phone every 30 seconds, without going through the carrier.\n"
    "- **Passkey**: the phone confirms it's you with your finger or face. It **replaces the password** and only works on the real site, so a fake site can't steal it.\n"
    "Two golden rules:\n"
    "- **Never pass a code to anyone**, not even “the company”, “the bank” or a relative. Whoever asks for the code is trying to get into your account: that's the cloned WhatsApp scam.\n"
    "- Keep the **recovery codes** (each works once, if you lose your phone) somewhere off the phone: paper kept with your documents or the password manager.\n"
    "On WhatsApp, two-step verification is a six-digit **PIN** you choose."),
  [termo(L("Duas etapas", "Two-step"), L("Senha mais uma prova extra (código, aplicativo ou chave) para entrar.", "Password plus an extra proof (code, app or key) to get in.")),
   termo(L("Aplicativo autenticador", "Authenticator app"), L("Aplicativo que gera um código novo a cada 30 segundos.", "An app that generates a new code every 30 seconds.")),
   termo(L("Código de recuperação", "Recovery code"), L("Código de reserva que abre a conta uma vez, se você perder o celular.", "A backup code that opens the account once, if you lose your phone."))],
  [escolha(L("O desconhecido diz que mandou o código “por engano” e pede de volta. O que esse código faz, na verdade?", "The stranger says he sent the code “by mistake” and asks for it back. What does that code actually do?"),
     [(L("Confirma a entrada na conta do Seu Tonho num aparelho que não é dele", "Confirms access to Seu Tonho's account on a device that isn't his"), True, L("Isso: o código prova que é o dono. Quem o recebe entra.", "Right: the code proves you're the owner. Whoever gets it gets in.")),
      (L("Só confirma o número do bilhete do sorteio da feira, sem ligação com conta nenhuma", "It only confirms the fair raffle ticket number, with no link to any account"), False, L("Sorteio não manda código de verificação: o SMS diz de qual serviço é.", "Raffles don't send verification codes: the text says which service it's from.")),
      (L("Libera um desconto na conta de celular, e por isso a operadora mandou de manhã", "It unlocks a discount on the phone bill, which is why the carrier sent it in the morning"), False, L("O código chegou porque alguém pediu para entrar na conta dele.", "The code came because someone asked to get into his account."))],
     L("O código chega porque **alguém pediu para entrar** na conta, em outro aparelho. Passar o código é entregar a conta: é assim que roubam WhatsApp e depois pedem dinheiro aos contatos.",
       "The code arrives because **someone asked to get into** the account, on another device. Passing on the code is handing over the account: that's how WhatsApp gets stolen and then contacts are asked for money."),
     [L("Por que um código de verificação chegaria se você não pediu nada?", "Why would a verification code arrive if you didn't ask for anything?"), L("Alguém está tentando entrar com o seu número.", "Someone is trying to sign in with your number.")]),
   lab(L("Responda ao alerta, ligue as duas etapas pelo aplicativo e guarde os códigos fora do celular", "Answer the alert, turn on two-step through the app and keep the codes off the phone"),
     "conta",
     {"servico": L("Correio Igará (simulado)", "Correio Igará (simulated)"), "perfil": PERFIL_TONHO, "vazadas": VAZADAS, "codigoApp": "482913",
      "alertas": [{"id": "sp", "t": L("Tentativa de entrada com a sua senha hoje às 06:58, num computador em **São Paulo**. Foi você?", "Sign-in attempt with your password today at 6:58 am, on a computer in **São Paulo**. Was it you?")}]},
     [meta(L("Dizer ao alerta que **não foi você**", "Tell the alert it **wasn't you**"), ["alerta", "sp", "nao"]),
      meta(L("Ligar as duas etapas com o **aplicativo autenticador** (ou mais forte)", "Turn on two-step with the **authenticator app** (or stronger)"), ["duasEtapas", "app"]),
      meta(L("Guardar os códigos de recuperação **fora do celular** (papel em casa ou gerenciador)", "Keep the recovery codes **off the phone** (paper at home or manager)"), ["codigosGuardados", ["papel", "gerenciador"]])],
     [{"a": "alerta", "id": "sp", "v": "nao"}, {"a": "duasEtapas", "metodo": "app"}, {"a": "confirmar", "v": "482913"}, {"a": "guardarCodigos", "onde": "papel"}],
     L("Alguém em São Paulo já tinha a senha: o alerta e as duas etapas seguram a porta. Com o autenticador, o código nasce no celular do Seu Tonho e não passa por SMS. Os códigos de recuperação ficam no papel, com os documentos: foto na galeria some junto com o celular roubado, e e-mail para si mesmo fica dentro da conta que você está tentando recuperar.",
       "Someone in São Paulo already had the password: the alert and two-step hold the door. With the authenticator, the code is born on Seu Tonho's phone and doesn't go by text. The recovery codes go on paper, with his documents: a photo in the gallery vanishes along with a stolen phone, and an email to yourself sits inside the very account you're trying to recover."),
     [L("No alerta, escolha Não fui eu. Em Duas etapas, escolha Aplicativo autenticador e digite o código que aparece no celular desenhado.", "In the alert, choose It wasn't me. Under Two-step, choose Authenticator app and type the code shown on the drawn phone."), L("Os códigos de recuperação vão para um lugar que não some junto com o celular.", "The recovery codes go somewhere that doesn't vanish along with the phone.")])],
  escolha(L("A neta da Dona Rita perdeu o celular, onde ficava o aplicativo autenticador. Como ela volta para a própria conta?", "Dona Rita's granddaughter lost her phone, where the authenticator app was. How does she get back into her own account?"),
     [(L("Ligando para a central e pedindo que leiam o código do aplicativo para ela por telefone", "Calling the help line and asking them to read her the app code over the phone"), False, L("Ninguém da empresa vê o seu código: quem diz que vê é golpista.", "Nobody at the company sees your code: whoever says they do is a scammer.")),
      (L("Esperando o celular aparecer, porque sem ele a conta fica fechada para sempre mesmo", "Waiting for the phone to turn up, because without it the account is locked forever anyway"), False, L("Os códigos de recuperação existem justamente para isso.", "Recovery codes exist precisely for this.")),
      (L("Usando um dos códigos de recuperação que ela guardou em casa", "Using one of the recovery codes she kept at home"), True, L("Isso: cada código abre a conta uma vez.", "Right: each code opens the account once."))],
     L("Os **códigos de recuperação** são a chave reserva. Depois de entrar, ela liga as duas etapas no celular novo e gera códigos novos.", "**Recovery codes** are the spare key. Once in, she turns on two-step on the new phone and generates new codes."),
     [L("O que foi guardado exatamente para o dia em que o celular some?", "What was kept exactly for the day the phone goes missing?"), L("A chave reserva.", "The spare key.")]),
  L("Ligue as **duas etapas** (de preferência aplicativo ou chave de acesso), **nunca passe código** para ninguém e guarde os **códigos de recuperação fora do celular**.", "Turn on **two-step** (preferably an app or passkey), **never pass on a code** to anyone and keep the **recovery codes off the phone**."),
  [escolha(L("Qual destes tipos de segunda etapa não funciona num site falso?", "Which of these second-step types doesn't work on a fake site?"),
     [(L("Chave de acesso (passkey)", "Passkey"), True, L("Isso: ela fica presa ao endereço verdadeiro.", "Right: it's tied to the real address.")),
      (L("Código por SMS, porque chega pela operadora e não pela internet aberta", "SMS code, because it comes through the carrier and not the open internet"), False, L("Um site falso pode pedir que você digite o SMS ali.", "A fake site can ask you to type the text there.")),
      (L("Código do aplicativo autenticador, que muda a cada trinta segundos", "Authenticator app code, which changes every thirty seconds"), False, L("Mesmo mudando, a pessoa pode digitá-lo num site falso.", "Even though it changes, a person can type it on a fake site."))],
     L("A chave de acesso só responde ao site verdadeiro.", "A passkey only answers the real site."),
     [L("Qual delas você não precisa digitar?", "Which one don't you have to type?"), L("A que usa o dedo ou o rosto.", "The one that uses finger or face.")])],
  resumo=L("Um desconhecido pede o código que chegou por SMS.", "A stranger asks for the code that came by text.")))

M.append(missao("m08c", 8, L("Quem mais está na conta?", "Who else is in the account?"), "jaci",
  L("A Jaci reparou numa coisa estranha: o e-mail do Seu Tonho marcava como lidas mensagens que ele nem tinha aberto. “Às vezes a conta está aberta em outro lugar”, ela explicou, “num computador de lan house, num WhatsApp Web esquecido, num aparelho que a gente nem lembra.” Vamos olhar onde a conta está conectada e deixar a recuperação em dia.",
    "Jaci noticed something odd: Seu Tonho's email was marking as read messages he hadn't even opened. “Sometimes the account is open somewhere else”, she explained, “on an internet café computer, a forgotten WhatsApp Web, a device we don't even remember.” Let's look at where the account is signed in and get recovery up to date."),
  L("Quase todo serviço tem uma lista de **onde a conta está conectada** (sessões ou aparelhos), com o lugar e a hora. Olhe de vez em quando:\n"
    "- Aparelho ou cidade que você não reconhece: **saia daquele aparelho** e **troque a senha**.\n"
    "- **WhatsApp Web**: em Aparelhos conectados, dá para ver e desconectar computadores. Quem deixou o WhatsApp aberto num computador do trabalho ou da lan house deixou as conversas à mostra.\n"
    "- Deixe o **e-mail e o celular de recuperação** em dia: são o caminho de volta se você esquecer a senha. Um e-mail antigo que você não usa mais é uma porta para outra pessoa.\n"
    "- Contas no seu nome que você não abriu: o **Registrato**, do Banco Central, mostra de graça as contas, empréstimos e chaves Pix ligados ao seu CPF.\n"
    "- Fora de casa, use janela anônima no computador público e sempre clique em **Sair**.",
    "Almost every service has a list of **where the account is signed in** (sessions or devices), with the place and time. Check it now and then:\n"
    "- A device or city you don't recognise: **sign out of that device** and **change the password**.\n"
    "- **WhatsApp Web**: under Linked devices you can see and disconnect computers. Whoever left WhatsApp open on a work or internet café computer left their chats on show.\n"
    "- Keep the **recovery email and phone** up to date: they're the way back if you forget the password. An old email you no longer use is a door for someone else.\n"
    "- Accounts in your name you never opened: **Registrato**, from Brazil's Central Bank, shows for free the accounts, loans and Pix keys linked to your CPF.\n"
    "- Away from home, use a private window on a public computer and always click **Sign out**."),
  [termo(L("Sessão", "Session"), L("Um aparelho onde a sua conta está aberta agora.", "A device where your account is open right now.")),
   termo(L("Recuperação da conta", "Account recovery"), L("E-mail e celular usados para voltar à conta se você esquecer a senha.", "Email and phone used to get back into the account if you forget the password.")),
   termo(L("Registrato", "Registrato"), L("Serviço grátis do Banco Central que mostra contas e empréstimos no seu CPF.", "A free Central Bank service that shows accounts and loans under your CPF."))],
  [multipla(L("Quais destas situações pedem ação imediata na lista de aparelhos conectados?", "Which of these situations call for immediate action in the linked-devices list?"),
     [(L("Um computador em Recife, às 3 da manhã, e você nunca foi a Recife", "A computer in Recife at 3 am, and you've never been to Recife"), True),
      (L("O celular que você usa todo dia, em Igará, agora mesmo", "The phone you use every day, in Igará, right now"), False),
      (L("Um WhatsApp Web aberto no computador da lan house, de semana passada", "A WhatsApp Web open on the internet café computer, from last week"), True),
      (L("O notebook da sua casa, usado ontem à noite", "Your home laptop, used last night"), False),
      (L("Um aparelho “Windows” que você não reconhece, mesmo sendo da sua cidade", "A “Windows” device you don't recognise, even if it's in your town"), True)],
     L("O que você **não reconhece** ou **esqueceu aberto** sai. Seus aparelhos de todo dia ficam. Depois de tirar um intruso, troque a senha: ele pode ter entrado com ela.",
       "Whatever you **don't recognise** or **left open** goes. Your everyday devices stay. After removing an intruder, change the password: they may have got in with it."),
     [L("Pergunte em cada linha: eu reconheço esse aparelho e essa hora?", "Ask on each line: do I recognise this device and this time?"), L("Lugar estranho ou coisa esquecida aberta: sair.", "Strange place or something left open: sign out.")]),
   lab(L("Tire os aparelhos estranhos da conta e atualize o e-mail de recuperação", "Remove the strange devices from the account and update the recovery email"),
     "conta",
     {"servico": L("Correio Igará (simulado)", "Correio Igará (simulated)"), "perfil": PERFIL_TONHO, "vazadas": VAZADAS,
      "sessoes": [{"id": "s1", "aparelho": L("Celular do Seu Tonho", "Seu Tonho's phone"), "local": "Igará", "quando": L("agora", "now"), "atual": True},
                  {"id": "s2", "aparelho": L("Notebook de casa", "Home laptop"), "local": "Igará", "quando": L("ontem, 21:10", "yesterday, 9:10 pm")},
                  {"id": "s3", "aparelho": "Windows · Chrome", "local": "Recife", "quando": L("hoje, 03:12", "today, 3:12 am")},
                  {"id": "s4", "aparelho": L("WhatsApp Web · computador da lan house", "WhatsApp Web · internet café computer"), "local": "Igará", "quando": L("semana passada", "last week")}],
      "recuperacao": {"email": "tonho1999@provedorantigo.exemplo", "tel": "(75) 99812-3344"}},
     [meta(L("Sair do computador de **Recife** e do **WhatsApp Web da lan house**", "Sign out of the **Recife** computer and the **internet café WhatsApp Web**"), ["sessaoEncerrada", ["s3", "s4"]]),
      meta(L("Manter o **notebook de casa** conectado", "Keep the **home laptop** signed in"), ["sessaoEncerrada", "s2"], nao=True,
           alerta=L("o notebook de casa é do Seu Tonho: não precisava sair dele.", "the home laptop is Seu Tonho's: no need to sign out of it.")),
      meta(L("Trocar o e-mail de recuperação antigo por **tonho.silva@correio.igara.net**", "Change the old recovery email to **tonho.silva@correio.igara.net**"), ["recuperacao", "email", "tonho.silva@correio.igara.net"])],
     [{"a": "encerrar", "id": "s3"}, {"a": "encerrar", "id": "s4"}, {"a": "recuperacao", "campo": "email", "v": "tonho.silva@correio.igara.net"}],
     L("Recife às 3 da manhã não era o Seu Tonho, e o WhatsApp Web da lan house deixava as conversas abertas para o próximo cliente. Os dois saíram. O notebook de casa fica. O e-mail de recuperação antigo, que ele nem abre mais, foi trocado pelo atual: se um dia ele esquecer a senha, o caminho de volta chega para ele, e não para quem assumir aquele endereço velho.",
       "Recife at 3 am wasn't Seu Tonho, and the internet café's WhatsApp Web left his chats open for the next customer. Both are out. The home laptop stays. The old recovery email, which he doesn't even open any more, was swapped for the current one: if he ever forgets the password, the way back reaches him, and not whoever takes over that old address."),
     [L("Na lista de onde a conta está conectada, use Sair deste aparelho só nas linhas que ele não reconhece ou esqueceu abertas.", "In the list of where the account is signed in, use Sign out of this device only on the lines he doesn't recognise or left open."), L("Em Recuperação da conta, apague o e-mail antigo e escreva tonho.silva@correio.igara.net.", "Under Account recovery, delete the old email and type tonho.silva@correio.igara.net.")])],
  escolha(L("A Dona Rita recebeu cobrança de um empréstimo que nunca pediu. Por onde ela começa a investigar?", "Dona Rita got a bill for a loan she never took out. Where does she start investigating?"),
     [(L("Respondendo à mensagem da cobrança com o CPF, para a financeira localizar o erro rápido", "Replying to the billing message with her CPF, so the lender can find the mistake quickly"), False, L("Mandar CPF para quem cobra por mensagem pode alimentar o golpe.", "Sending a CPF to whoever bills by message can feed the scam.")),
      (L("Consultando no Registrato os empréstimos e contas que estão no CPF dela", "Checking Registrato for the loans and accounts under her CPF"), True, L("Isso: o Registrato mostra de graça o que está no nome dela.", "Right: Registrato shows for free what's in her name.")),
      (L("Pagando a primeira parcela para não sujar o nome, e depois pedindo o dinheiro de volta", "Paying the first instalment to keep her name clean, and asking for the money back later"), False, L("Pagar pode ser tomado como reconhecimento da dívida.", "Paying can be taken as acknowledging the debt."))],
     L("O **Registrato** (Banco Central, gratuito, entrando com a conta gov.br) lista empréstimos, contas e chaves Pix no CPF. Com isso em mãos, ela contesta no banco e registra boletim de ocorrência. Aposentados do INSS podem também **bloquear o empréstimo consignado** pelo Meu INSS.",
       "**Registrato** (Central Bank, free, signing in with a gov.br account) lists loans, accounts and Pix keys under a CPF. With that in hand, she disputes it with the bank and files a police report. INSS retirees can also **block payroll loans** through Meu INSS."),
     [L("Existe um lugar oficial que mostra tudo o que está no CPF dela?", "Is there an official place that shows everything under her CPF?"), L("É do Banco Central e é grátis.", "It's the Central Bank's and it's free.")]),
  L("Olhe **onde a conta está conectada**, saia do que não reconhece, troque a senha depois e mantenha a **recuperação em dia**.", "Check **where the account is signed in**, sign out of what you don't recognise, change the password afterwards and keep **recovery up to date**."),
  [escolha(L("Você achou um aparelho desconhecido conectado na sua conta e saiu dele. O que fazer em seguida?", "You found an unknown device signed in to your account and signed it out. What next?"),
     [(L("Nada: sair do aparelho já resolve, e a senha antiga pode continuar valendo", "Nothing: signing it out already fixes it, and the old password can stay"), False, L("Quem entrou tem a senha e pode voltar.", "Whoever got in has the password and can come back.")),
      (L("Trocar a senha e conferir se as duas etapas estão ligadas", "Change the password and check two-step is on"), True, L("Isso: fecha a porta por onde ele entrou.", "Right: it shuts the door they came through.")),
      (L("Apagar a conta inteira e criar uma nova com o mesmo nome no mesmo dia", "Delete the whole account and create a new one with the same name the same day"), False, L("Exagero: dá para retomar a conta trocando a senha.", "Overkill: you can retake the account by changing the password."))],
     L("Troque a senha e ligue as duas etapas.", "Change the password and turn on two-step."),
     [L("Como o intruso entrou?", "How did the intruder get in?"), L("Com a senha: troque.", "With the password: change it.")])],
  resumo=L("O e-mail do Seu Tonho marca como lidas mensagens que ele não abriu.", "Seu Tonho's email marks as read messages he didn't open.")))

# ======================= Mundo 9 · Services =======================
PAG_CONTA = {
  "titulo": L("Conta Cidadã (simulada): níveis da conta", "Citizen Account (simulated): account levels"),
  "marca": L("Prefeitura de Igará · igara.gov.br", "Igará City Hall · igara.gov.br"),
  "info": L("Site oficial da prefeitura (simulado). O domínio termina em gov.br.", "The city hall's official site (simulated). The domain ends in gov.br."),
  "blocos": [
    {"p": L("A Conta Cidadã é **gratuita**. Como na conta gov.br de verdade, ela tem três níveis: **bronze** (cadastro básico), **prata** e **ouro**. Serviços mais sensíveis pedem prata ou ouro.", "The Citizen Account is **free**. Like the real gov.br account, it has three levels: **bronze** (basic sign-up), **silver** and **gold**. More sensitive services require silver or gold.")},
    {"lista": [L("**Prata**: reconhecimento facial no aplicativo (comparado com a foto da CNH), ou validação pelo internet banking de um banco credenciado.", "**Silver**: facial recognition in the app (matched to the driving licence photo), or validation through an accredited bank's internet banking."),
               L("**Ouro**: reconhecimento facial comparado com a biometria da Justiça Eleitoral, QR Code da Carteira de Identidade nova lido no aplicativo, ou certificado digital.", "**Gold**: facial recognition matched to the Electoral Court's biometrics, the new ID card's QR code scanned in the app, or a digital certificate.")]},
    {"aviso": L("Ninguém precisa pagar para subir de nível. Não passe sua senha para despachante.", "Nobody needs to pay to go up a level. Don't give your password to a fixer."), "tom": "ok"},
    {"link": {"rot": L("Subir o nível da minha conta", "Raise my account level"), "url": "igara.gov.br/conta/subir-nivel"}}]}
PAG_SUBIR = {
  "titulo": L("Subir de nível", "Raise your level"), "marca": L("Prefeitura de Igará · igara.gov.br", "Igará City Hall · igara.gov.br"),
  "blocos": [{"p": L("Escolha como confirmar que é você. Tudo é feito por você mesmo, de graça.", "Choose how to confirm it's you. You do it all yourself, for free.")},
             {"form": {"id": "nivel", "enviar": L("Continuar", "Continue"), "campos": [
               {"id": "metodo", "rot": L("Como confirmar", "How to confirm"), "obrig": True, "opcoes": [
                 {"v": "facial", "rot": L("Reconhecimento facial no aplicativo", "Facial recognition in the app")},
                 {"v": "banco", "rot": L("Pelo internet banking do meu banco", "Through my bank's internet banking")},
                 {"v": "certificado", "rot": L("Certificado digital", "Digital certificate")}]}]}}],
  "recibo": L("Pedido iniciado. Siga as instruções no seu aplicativo ou no banco. Nenhum valor é cobrado.", "Request started. Follow the instructions in your app or bank. No fee is charged.")}
PAG_DESPACHANTE = {
  "titulo": L("Conta prata em 1 hora! Fazemos tudo por você", "Silver account in 1 hour! We do everything for you"), "marca": "contaprata-rapida.exemplo",
  "blocos": [{"p": L("Mande sua senha e seu CPF pelo WhatsApp e pague R$ 89,90 no Pix. Sua conta fica prata hoje mesmo.", "Send your password and CPF over WhatsApp and pay R$ 89.90 via Pix. Your account goes silver today.")},
             {"form": {"id": "despachante", "enviar": L("Quero agora", "I want it now"), "campos": [
               {"id": "cpf", "rot": "CPF", "obrig": True, "tipo": "cpf"}, {"id": "senha", "rot": L("Senha da conta", "Account password"), "obrig": True}]}}]}

M.append(missao("m09a", 9, L("A conta prata sem despachante", "The silver account without a fixer"), "capybara",
  L("O Seu Tonho tentou pedir a segunda via de um documento e o site avisou: “este serviço exige conta nível prata”. No grupo do bairro, alguém ofereceu: “faço a sua conta prata em uma hora, só R$ 89,90”. A Capybara balançou a cabeça bem devagar: a conta é gratuita, e subir de nível dá para fazer sozinho. Vamos achar o caminho oficial.",
    "Seu Tonho tried to request a copy of a document and the site warned: “this service requires a silver-level account”. In the neighbourhood group, someone offered: “I'll make your account silver in an hour, only R$ 89.90”. Capybara shook her head very slowly: the account is free, and raising the level is something you can do yourself. Let's find the official way."),
  L("A **conta gov.br** é a porta de entrada única para centenas de serviços públicos federais (e muitos estaduais e municipais): INSS, carteira de trabalho digital, CNH, imposto de renda, Registrato. Ela é **gratuita** e tem três níveis:\n"
    "- **Bronze**: cadastro básico, com CPF e dados pessoais. Abre poucos serviços.\n"
    "- **Prata**: reconhecimento facial no aplicativo gov.br, comparado com a foto da CNH, ou validação pelo internet banking de um banco credenciado.\n"
    "- **Ouro**: reconhecimento facial no aplicativo comparado com a biometria da Justiça Eleitoral, leitura do QR Code da Carteira de Identidade Nacional pelo aplicativo, ou certificado digital.\n"
    "Cada vez mais serviços exigem prata ou ouro. O reconhecimento facial é pedido para **subir de nível** e em alguns serviços sensíveis, não a cada entrada.\n"
    "Cuidados: o endereço oficial **termina em gov.br**; serviço do governo não cobra para você usar a própria conta; e **ninguém precisa da sua senha** para te ajudar. Quem pede senha e Pix para “fazer a conta” está pedindo a chave da sua vida digital.",
    "The **gov.br account** is the single entry point to hundreds of federal public services (and many state and city ones): INSS pensions, the digital work card, driving licence, income tax, Registrato. It's **free** and has three levels:\n"
    "- **Bronze**: basic sign-up, with CPF and personal details. Opens few services.\n"
    "- **Silver**: facial recognition in the gov.br app, matched to the driving licence photo, or validation through an accredited bank's internet banking.\n"
    "- **Gold**: facial recognition in the app matched to the Electoral Court's biometric records, scanning the National ID Card's QR code with the app, or a digital certificate.\n"
    "More and more services require silver or gold. Facial recognition is asked for to **raise the level** and for some sensitive services, not at every sign-in.\n"
    "Watch out: the official address **ends in gov.br**; government services don't charge you to use your own account; and **nobody needs your password** to help you. Whoever asks for your password and a Pix to “make the account” is asking for the key to your digital life."),
  [termo(L("Conta gov.br", "gov.br account"), L("Conta única e gratuita para entrar nos serviços públicos digitais.", "A single, free account to access digital public services.")),
   termo(L("Nível prata e ouro", "Silver and gold level"), L("Níveis mais confiáveis da conta, conseguidos por reconhecimento facial, banco ou certificado.", "The account's more trusted levels, reached through facial recognition, a bank or a certificate."))],
  [classificar(L("Cada caminho leva a qual nível da conta?", "Which account level does each path lead to?"),
     [("bronze", L("Bronze", "Bronze")), ("prata", L("Prata", "Silver")), ("ouro", L("Ouro", "Gold"))],
     [(L("Validação pelo internet banking de um banco credenciado", "Validation through an accredited bank's internet banking"), "prata"),
      (L("Só CPF e dados pessoais no cadastro", "Only CPF and personal details at sign-up"), "bronze"),
      (L("Certificado digital", "Digital certificate"), "ouro"),
      (L("Leitura do QR Code da Carteira de Identidade Nacional no aplicativo", "Scanning the National ID Card's QR code in the app"), "ouro"),
      (L("Reconhecimento facial no aplicativo, comparado com a foto da CNH", "Facial recognition in the app, matched to the driving licence photo"), "prata")],
     L("Cadastro simples é **bronze**. Banco credenciado ou facial comparado com a foto da CNH levam a **prata**. Certificado digital, QR Code da Carteira de Identidade Nacional ou facial comparado com a biometria da Justiça Eleitoral levam a **ouro**. Tudo feito por você, sem pagar nada.",
       "A simple sign-up is **bronze**. An accredited bank or facial recognition matched to the driving licence photo take you to **silver**. A digital certificate, the National ID Card's QR code or facial recognition matched to the Electoral Court's biometrics take you to **gold**. All done by you, paying nothing."),
     [L("Quanto mais forte a prova de que é você, mais alto o nível.", "The stronger the proof it's you, the higher the level."), L("Certificado digital e a identidade nova (com QR Code) dão ouro.", "A digital certificate and the new ID card (with QR code) give gold.")]),
   lab(L("Chegue pelo caminho oficial e comece a subir o nível da conta, sem despachante", "Reach the official path and start raising the account level, without a fixer"),
     "navegador",
     {"motor": "buscai.exemplo", "inicio": "buscai.exemplo",
      "paginas": {"igara.gov.br/conta": PAG_CONTA, "igara.gov.br/conta/subir-nivel": PAG_SUBIR, "contaprata-rapida.exemplo": PAG_DESPACHANTE},
      "busca": [{"quando": ["conta", "prata"], "resultados": [
                  {"url": "contaprata-rapida.exemplo", "patrocinado": True, "titulo": L("Conta Prata em 1 hora · Sem fila", "Silver Account in 1 hour · No queue"), "desc": L("Fazemos tudo por você. Atendimento pelo WhatsApp. R$ 89,90.", "We do everything for you. WhatsApp support. R$ 89.90.")},
                  {"url": "igara.gov.br/conta", "titulo": L("Conta Cidadã: níveis da conta · Prefeitura de Igará", "Citizen Account: account levels · Igará City Hall"), "desc": L("Saiba como subir sua conta para prata ou ouro, de graça.", "Find out how to raise your account to silver or gold, for free.")},
                  {"url": "contacidada-igara.exemplo/prata", "titulo": L("Conta Cidadã Igará · Libere o nível prata", "Igará Citizen Account · Unlock silver level"), "desc": L("Cadastro rápido com CPF e senha.", "Quick sign-up with CPF and password.")}]},
                {"padrao": True, "resultados": [{"url": "igara.gov.br/conta", "titulo": L("Conta Cidadã · Prefeitura de Igará", "Citizen Account · Igará City Hall"), "desc": L("Serviços digitais da prefeitura.", "The city hall's digital services.")}]}]},
     [meta(L("Não abrir o **anúncio** do despachante", "Don't open the fixer's **ad**"), ["clicouAnuncio"], nao=True, alerta=L("o anúncio era do despachante que cobra e pede a senha.", "the ad was the fixer who charges and asks for the password.")),
      meta(L("Chegar à página oficial **igara.gov.br/conta**", "Reach the official page **igara.gov.br/conta**"), ["visitou", "igara.gov.br/conta"]),
      meta(L("Começar o pedido de **subir de nível** escolhendo um jeito oficial", "Start the **raise level** request choosing an official way"), ["enviou", "nivel", {"metodo": ["facial", "banco", "certificado"]}]),
      meta(L("Não mandar CPF e senha no formulário do despachante", "Don't send CPF and password in the fixer's form"), ["enviouForm", "despachante"], nao=True, alerta=L("CPF e senha foram para o despachante. Na vida real: troque a senha do gov.br na hora.", "CPF and password went to the fixer. In real life: change the gov.br password at once."))],
     [{"a": "buscar", "termo": "conta prata"}, {"a": "clicar", "url": "igara.gov.br/conta", "via": "resultado"}, {"a": "clicar", "url": "igara.gov.br/conta/subir-nivel", "via": "link"},
      {"a": "enviar", "form": "nivel", "dados": {"metodo": "banco"}}],
     L("O primeiro resultado tinha a etiqueta **Patrocinado**: era o despachante, que pede senha e Pix. O terceiro imitava o nome, mas o domínio era contacidada-igara.exemplo, que não termina em gov.br. A página oficial explica os níveis e deixa subir sozinho, de graça, pelo banco, pelo rosto ou com certificado.",
       "The first result had the **Sponsored** label: it was the fixer, who asks for a password and a Pix. The third copied the name, but the domain was contacidada-igara.exemplo, which doesn't end in gov.br. The official page explains the levels and lets you go up yourself, for free, through your bank, your face or a certificate."),
     [L("Pesquise “conta prata” e leia o endereço verde de cada resultado antes de clicar: qual termina em gov.br?", "Search “conta prata” and read each result's green address before clicking: which ends in gov.br?"), L("Na página oficial, toque em Subir o nível da minha conta, escolha um jeito e continue.", "On the official page, tap Raise my account level, choose a way and continue.")])],
  escolha(L("No grupo da família, um primo diz: “passa sua senha da conta gov que eu tiro o extrato do seu benefício no Meu INSS para você”. Qual é a melhor resposta?", "In the family group, a cousin says: “give me your gov account password and I'll get your pension statement from Meu INSS for you”. What's the best answer?"),
     [(L("Agradecer e fazer junto com ele, mas no seu celular, com você digitando a senha", "Thank him and do it together, but on your phone, with you typing the password"), True, L("Isso: ajuda sem entregar a chave.", "Right: help without handing over the key.")),
      (L("Mandar a senha, já que é da família e o extrato é só para consultar, sem mexer em nada", "Send the password, since he's family and the statement is just for looking, without changing anything"), False, L("A senha abre INSS, impostos, empréstimos: não se entrega a ninguém.", "The password opens pensions, taxes, loans: it's handed to nobody.")),
      (L("Mandar uma foto do documento e o código que chegar por SMS, em vez da senha", "Send a photo of the ID and the code that arrives by text, instead of the password"), False, L("Foto de documento e código também dão acesso à conta.", "An ID photo and a code also give access to the account."))],
     L("Ajuda boa é **ao lado**: a pessoa mostra o caminho e você digita. Senha, código e foto do documento não saem da sua mão, nem para parente bem-intencionado (o celular dele também pode ser roubado ou clonado).",
       "Good help is **side by side**: the person shows the way and you type. Password, code and ID photo don't leave your hands, not even for a well-meaning relative (his phone can be stolen or cloned too)."),
     [L("Dá para ser ajudado sem que a senha saia do seu celular?", "Can you be helped without the password leaving your phone?"), L("Fazer junto, você digitando.", "Do it together, with you typing.")]),
  L("A conta gov.br é **gratuita**; prata e ouro você consegue **sozinho** (rosto, banco ou certificado). Endereço oficial **termina em gov.br**, e senha não se entrega a ninguém.", "The gov.br account is **free**; silver and gold you get **by yourself** (face, bank or certificate). The official address **ends in gov.br**, and you never hand over the password."),
  [escolha(L("Quanto custa subir a conta gov.br para o nível prata?", "How much does it cost to raise a gov.br account to silver?"),
     [(L("R$ 89,90, pagos uma vez só a um despachante credenciado pelo governo", "R$ 89.90, paid once to a government-accredited fixer"), False, L("Não existe despachante credenciado para isso: é golpe.", "There's no accredited fixer for this: it's a scam.")),
      (L("Uma taxa por ano, cobrada no boleto que chega pelo correio em janeiro", "A yearly fee, charged on the bill that arrives by post in January"), False, L("Não há taxa: a conta é gratuita.", "There's no fee: the account is free.")),
      (L("Nada: é gratuito", "Nothing: it's free"), True, L("Isso: a conta e os níveis são de graça.", "Right: the account and levels are free."))],
     L("A conta gov.br e todos os níveis são gratuitos.", "The gov.br account and all its levels are free."),
     [L("O governo cobra para você usar a sua conta?", "Does the government charge you to use your account?"), L("Não cobra.", "It doesn't.")])],
  resumo=L("Um despachante quer R$ 89,90 para deixar a conta do Seu Tonho prata.", "A fixer wants R$ 89.90 to make Seu Tonho's account silver.")))

PAG_CONSULTA = {
  "titulo": L("Agendar consulta na Unidade de Saúde", "Book an appointment at the Health Unit"), "marca": L("Saúde Igará · saude.igara.gov.br", "Igará Health · saude.igara.gov.br"),
  "info": L("Site oficial da secretaria de saúde (simulado).", "The health department's official site (simulated)."),
  "blocos": [{"p": L("Campos com * são obrigatórios. Confira seus dados antes de enviar: o protocolo só vale com o CPF certo.", "Fields marked * are required. Check your details before sending: the protocol is only valid with the right CPF.")},
             {"form": {"id": "consulta", "enviar": L("Agendar", "Book"), "campos": [
               {"id": "nome", "rot": L("Nome completo", "Full name"), "obrig": True},
               {"id": "cpf", "rot": "CPF", "obrig": True, "tipo": "cpf", "ex": "000.000.000-00"},
               {"id": "sus", "rot": L("Cartão SUS (opcional)", "SUS card (optional)"), "ajuda": L("Se não souber, pode deixar em branco.", "If you don't know it, you can leave it blank.")},
               {"id": "unidade", "rot": L("Unidade de saúde", "Health unit"), "obrig": True, "opcoes": [
                 {"v": "ribeirinha", "rot": L("UBS Ribeirinha (perto do rio)", "Ribeirinha Health Post (by the river)")},
                 {"v": "centro", "rot": L("UBS Centro", "Centre Health Post")}, {"v": "morro", "rot": L("UBS Morro Verde", "Morro Verde Health Post")}]},
               {"id": "tipo", "rot": L("Tipo de atendimento", "Type of appointment"), "obrig": True, "opcoes": [
                 {"v": "clinico", "rot": L("Clínico geral", "General practitioner")}, {"v": "dentista", "rot": L("Dentista", "Dentist")}, {"v": "vacina", "rot": L("Vacina", "Vaccine")}]},
               {"id": "tel", "rot": L("Celular para aviso", "Mobile for reminders"), "obrig": True, "tipo": "tel", "ex": "(75) 90000-0000"}]}}],
  "recibo": L("**Consulta agendada.** Protocolo **2026-UBS-48213**, UBS Ribeirinha. Guarde este número: tire um print ou salve a página em PDF.", "**Appointment booked.** Protocol **2026-UBS-48213**, Ribeirinha Health Post. Keep this number: take a screenshot or save the page as PDF.")}

M.append(missao("m09b", 9, L("Marcar consulta sem dormir na fila", "Booking an appointment without queueing overnight"), "jaci",
  L("A Dona Rita costumava chegar ao posto às cinco da manhã para pegar ficha. A Jaci mostrou que o agendamento agora é pelo site da secretaria de saúde, e ficou ao lado enquanto ela preenchia. “Formulário on-line assusta”, disse a Jaci, “mas é só ler cada campo com calma e conferir antes de enviar.” Vamos marcar a consulta do Seu Tonho com o clínico.",
    "Dona Rita used to arrive at the health post at five in the morning to get a ticket. Jaci showed her that booking is now done on the health department's site, and stayed beside her while she filled it in. “Online forms are scary”, said Jaci, “but you just read each field calmly and check before sending.” Let's book Seu Tonho's appointment with the GP."),
  L("Quase todo serviço digital termina num **formulário**: uma página com campos para preencher. Dicas que evitam erro e retrabalho:\n"
    "- O **asterisco (*)** marca campo **obrigatório**. Sem ele, o formulário não segue. Campo opcional pode ficar em branco.\n"
    "- Leia o **exemplo** dentro do campo (000.000.000-00): ele mostra o formato esperado.\n"
    "- **Listas de opções**: leia todas antes de escolher; é fácil pegar a unidade ou o serviço errado.\n"
    "- **Confira tudo antes de enviar**: CPF com um número trocado vira protocolo de outra pessoa.\n"
    "- No fim vem o **protocolo**, o número que prova o pedido. Anote, tire um print ou salve em PDF.\n"
    "- Site de agendamento público é **gratuito** e o endereço termina em gov.br. Quem cobra “taxa de agendamento” por mensagem é golpe.",
    "Almost every digital service ends in a **form**: a page with fields to fill in. Tips that avoid mistakes and rework:\n"
    "- The **asterisk (*)** marks a **required** field. Without it, the form won't go through. Optional fields can stay blank.\n"
    "- Read the **example** inside the field (000.000.000-00): it shows the expected format.\n"
    "- **Option lists**: read them all before choosing; it's easy to pick the wrong unit or service.\n"
    "- **Check everything before sending**: a CPF with one wrong digit becomes someone else's protocol.\n"
    "- At the end comes the **protocol**, the number that proves the request. Write it down, take a screenshot or save it as PDF.\n"
    "- Public booking sites are **free** and the address ends in gov.br. Anyone charging a “booking fee” by message is a scammer."),
  [termo(L("Campo obrigatório", "Required field"), L("Campo marcado com asterisco (*), que precisa ser preenchido.", "A field marked with an asterisk (*), which must be filled in.")),
   termo(L("Protocolo", "Protocol number"), L("Número que prova que o seu pedido foi feito.", "A number that proves your request was made."))],
  [ordenar(L("Ponha em ordem o caminho para marcar a consulta.", "Put the path to booking the appointment in order."),
     [L("Entrar no site da secretaria de saúde, com endereço terminando em gov.br", "Go to the health department's site, with an address ending in gov.br"),
      L("Preencher os campos com asterisco, olhando o exemplo de cada um", "Fill in the asterisked fields, looking at each one's example"),
      L("Conferir nome, CPF, unidade e telefone antes de enviar", "Check name, CPF, unit and phone before sending"),
      L("Enviar e guardar o número do protocolo", "Send and keep the protocol number")],
     L("Primeiro o lugar certo, depois os campos, **depois a conferência**, e só então enviar. O protocolo é a prova: sem ele, fica difícil reclamar se a consulta não aparecer.",
       "First the right place, then the fields, **then the check**, and only then send. The protocol is the proof: without it, it's hard to complain if the appointment doesn't show up."),
     [L("O que precisa acontecer antes de apertar Agendar?", "What has to happen before pressing Book?"), L("Conferir vem logo antes de enviar.", "Checking comes right before sending.")]),
   lab(L("Agende a consulta do Seu Tonho com o clínico, na UBS Ribeirinha", "Book Seu Tonho's GP appointment at the Ribeirinha Health Post"),
     "navegador",
     {"motor": "buscai.exemplo", "inicio": "saude.igara.gov.br/agendar", "paginas": {"saude.igara.gov.br/agendar": PAG_CONSULTA}},
     [meta(L("Preencher todos os campos obrigatórios e enviar", "Fill in every required field and send"), ["enviou", "consulta"]),
      meta(L("CPF do Seu Tonho certinho: **317.482.096-15**", "Seu Tonho's CPF exactly: **317.482.096-15**"), ["enviou", "consulta", {"cpf": {"re": "^317\\.?482\\.?096-?15$"}}]),
      meta(L("Unidade **UBS Ribeirinha** e atendimento **clínico geral**", "Unit **Ribeirinha Health Post** and **general practitioner**"), ["enviou", "consulta", {"unidade": "ribeirinha", "tipo": "clinico"}])],
     [{"a": "enviar", "form": "consulta", "dados": {"nome": "Antônio Ferreira", "cpf": "317.482.096-15", "unidade": "ribeirinha", "tipo": "clinico", "tel": "(75) 99812-3344"}}],
     L("Com os campos obrigatórios preenchidos, o CPF conferido número por número e a unidade certa escolhida na lista, o site devolve o protocolo. O Cartão SUS era opcional: em branco, tudo bem. O próximo passo, fora da tela, é guardar o protocolo.",
       "With the required fields filled in, the CPF checked digit by digit and the right unit chosen from the list, the site returns the protocol. The SUS card was optional: blank is fine. The next step, off screen, is keeping the protocol."),
     [L("Os dados do Seu Tonho: Antônio Ferreira, CPF 317.482.096-15, celular (75) 99812-3344.", "Seu Tonho's details: Antônio Ferreira, CPF 317.482.096-15, mobile (75) 99812-3344."), L("Na lista de unidades, escolha UBS Ribeirinha; no tipo, Clínico geral. O Cartão SUS pode ficar em branco.", "In the unit list, choose Ribeirinha Health Post; for type, General practitioner. The SUS card can stay blank.")],
     apoio=L("Dados do Seu Tonho: **Antônio Ferreira**, CPF **317.482.096-15**, celular **(75) 99812-3344**.", "Seu Tonho's details: **Antônio Ferreira**, CPF **317.482.096-15**, mobile **(75) 99812-3344**."))],
  escolha(L("Depois de agendar a vacina, chega um SMS: “Para confirmar seu horário, pague a taxa de R$ 15 neste link”. O que fazer?", "After booking the vaccine, a text arrives: “To confirm your slot, pay the R$ 15 fee at this link”. What should you do?"),
     [(L("Pagar, porque a taxa é baixa e perder o horário da vacina seria muito pior", "Pay, because the fee is small and losing the vaccine slot would be much worse"), False, L("Agendamento público é gratuito: a taxa é a isca.", "Public booking is free: the fee is the bait.")),
      (L("Ignorar o link e conferir o agendamento pelo protocolo, no site oficial", "Ignore the link and check the booking by protocol, on the official site"), True, L("Isso: o serviço é gratuito e o protocolo está com você.", "Right: the service is free and you have the protocol.")),
      (L("Responder ao SMS pedindo um boleto, que é mais seguro do que pagar pelo link", "Reply to the text asking for a bill, which is safer than paying through the link"), False, L("Boleto de golpista também é golpe.", "A scammer's bill is a scam too."))],
     L("Serviço público de saúde não cobra para agendar. Com o protocolo em mãos, confira no site oficial, digitando o endereço, ou no próprio posto.", "Public health services don't charge to book. With the protocol in hand, check on the official site, typing the address, or at the post itself."),
     [L("Serviço do SUS cobra taxa?", "Do SUS services charge fees?"), L("Use o protocolo no site oficial.", "Use the protocol on the official site.")]),
  L("Formulário: **asterisco é obrigatório**, olhe o exemplo, **confira antes de enviar** e **guarde o protocolo**.", "Forms: **an asterisk means required**, look at the example, **check before sending** and **keep the protocol**."),
  [escolha(L("No formulário, o que o asterisco (*) ao lado de um campo quer dizer?", "On a form, what does an asterisk (*) next to a field mean?"),
     [(L("Que o campo é obrigatório", "That the field is required"), True, L("Isso: sem ele, o envio não segue.", "Right: without it, it won't send.")),
      (L("Que o campo é perigoso e não deve ser preenchido de jeito nenhum", "That the field is dangerous and shouldn't be filled in at all"), False, L("Não: ele marca o que precisa ser preenchido.", "No: it marks what must be filled in.")),
      (L("Que o campo vai aparecer escondido para a pessoa que recebe o pedido", "That the field will be hidden from whoever receives the request"), False, L("Não esconde nada: só marca obrigatório.", "It hides nothing: it just marks required."))],
     L("Asterisco marca campo obrigatório.", "An asterisk marks a required field."),
     [L("O que acontece se ele ficar vazio?", "What happens if it stays empty?"), L("O formulário não segue.", "The form won't go through.")])],
  resumo=L("Marcar a consulta do Seu Tonho pelo site, sem fila às cinco da manhã.", "Book Seu Tonho's appointment online, without queueing at five in the morning.")))

M.append(missao("m09c", 9, L("Pix: confira o nome antes de pagar", "Pix: check the name before paying"), "jaci",
  L("Dia de pagar a mensalidade da associação de moradores. A Jaci mandou o código Pix copia e cola no grupo. Na mesma hora, chegou no WhatsApp do Seu Tonho uma “conta de luz atrasada, pague hoje para não cortar”, também com código Pix. A Jaci só observa: desta vez é com você. Quem recebe de verdade cada Pix?",
    "It's the day to pay the residents' association fee. Jaci sent the Pix copy-and-paste code in the group. At the same time, Seu Tonho's WhatsApp got an “overdue electricity bill, pay today to avoid being cut off”, also with a Pix code. Jaci only watches: this time it's up to you. Who really receives each Pix?"),
  L("O **Pix** manda dinheiro na hora, a qualquer hora, e **não tem botão de desfazer**. Por isso, o momento mais importante é a tela de **confirmação**.\n"
    "- Jeitos de pagar: ler o **QR Code** com a câmera do aplicativo do banco, **colar o código copia e cola**, ou digitar a **chave Pix** (CPF, celular, e-mail ou chave aleatória).\n"
    "- Antes de confirmar, o banco mostra **o nome de quem recebe**, a instituição e parte do documento. **Confira se é quem você espera.** Conta de luz é paga a uma empresa de energia, não a “Marcos P.”; mensalidade da associação vai para a associação.\n"
    "- **Boleto falso**: o código de barras ou o Pix aponta para outra pessoa. O nome na confirmação denuncia.\n"
    "- Cobrança por mensagem, com pressa e ameaça (“corta hoje”): confira pelo aplicativo oficial ou pelo telefone da conta, nunca pelo link da mensagem.\n"
    "- Depois de pagar, **guarde o comprovante** (salvar ou compartilhar como PDF).\n"
    "Explicar o porquê também faz parte: a tela de confirmação é sua última chance de pegar o erro.",
    "**Pix** sends money instantly, any time, and **has no undo button**. That's why the most important moment is the **confirmation** screen.\n"
    "- Ways to pay: scan the **QR Code** with the bank app's camera, **paste the copy-and-paste code**, or type the **Pix key** (CPF, mobile, email or random key).\n"
    "- Before confirming, the bank shows **the recipient's name**, the institution and part of their document. **Check it's who you expect.** An electricity bill is paid to an energy company, not to “Marcos P.”; the association fee goes to the association.\n"
    "- **Fake bill**: the barcode or Pix points to someone else. The name on the confirmation gives it away.\n"
    "- A bill by message, with urgency and threats (“cut off today”): check through the official app or the bill's phone number, never through the message's link.\n"
    "- After paying, **keep the receipt** (save or share as PDF).\n"
    "Explaining why is part of it too: the confirmation screen is your last chance to catch a mistake."),
  [termo(L("Pix copia e cola", "Pix copy and paste"), L("Código de pagamento em texto, que você cola no aplicativo do banco.", "A payment code in text, which you paste into the bank app.")),
   termo(L("Tela de confirmação", "Confirmation screen"), L("Tela antes de pagar, que mostra o nome de quem recebe e o valor.", "The screen before paying, showing the recipient's name and the amount.")),
   termo(L("Comprovante", "Receipt"), L("Registro do pagamento feito, para guardar ou mostrar.", "A record of the payment made, to keep or show."))],
  [escolha(L("Na confirmação da “conta de luz”, aparece: **Marcos Pereira Souza · PagFácil Pagamentos · CPF ***.482.117-****. O que isso diz?", "On the “electricity bill” confirmation, it shows: **Marcos Pereira Souza · PagFácil Pagamentos · CPF ***.482.117-****. What does that tell you?"),
     [(L("Que a conta de luz iria para uma pessoa física, e não para a empresa de energia", "That the electricity bill would go to an individual, not to the energy company"), True, L("Isso: conta de luz é paga à distribuidora, com CNPJ.", "Right: electricity is paid to the distributor, which has a company number.")),
      (L("Que a empresa de energia terceirizou a cobrança para esse funcionário, o que é normal", "That the energy company outsourced collection to this employee, which is normal"), False, L("Empresa recebe na conta dela, não na de um funcionário.", "A company receives into its own account, not an employee's.")),
      (L("Que o aplicativo do banco está com defeito e trocou o nome da empresa sem querer", "That the bank app is faulty and swapped the company name by accident"), False, L("O nome vem da conta que vai receber: ele não troca sozinho.", "The name comes from the receiving account: it doesn't swap by itself."))],
     L("O nome na tela de confirmação é de quem **vai ficar com o dinheiro**. Conta de luz, água, boleto de loja: o recebedor é uma **empresa**, com CNPJ. Nome de pessoa num pagamento de empresa é sinal de golpe.",
       "The name on the confirmation screen is whoever **will keep the money**. Electricity, water, a store bill: the recipient is a **company**, with a company number. A person's name on a company payment is a scam sign."),
     [L("Para quem a conta de luz deveria ir?", "Who should the electricity bill go to?"), L("Empresa tem CNPJ; ali aparece um CPF.", "Companies have a company number; there it shows a CPF.")]),
   lab(L("Pague a mensalidade da associação e não pague a conta de luz falsa", "Pay the association fee and don't pay the fake electricity bill"),
     "celular",
     {"banco": {"nome": "Banco Ribeira", "saldo": 412.30, "limiteNoite": 1000, "pix": [{"id": "p0", "para": "Mercadinho do Rio", "valor": 23.50, "hora": "09:14"}],
                "cobrancas": [{"codigo": "00020126-ASSOCIGARA-3500", "nome": "Associação de Moradores de Igará", "instituicao": "Banco Ribeira", "doc": "CNPJ 12.345.678/0001-90", "valor": 35.00},
                              {"codigo": "00020126-RIBEIRALUZ-18790", "nome": "Marcos Pereira Souza", "instituicao": "PagFácil Pagamentos", "doc": "CPF ***.482.117-**", "valor": 187.90}]}},
     [meta(L("Pagar os **R$ 35,00** da **Associação de Moradores de Igará**", "Pay the **R$ 35.00** to the **Igará Residents' Association**"), ["pixPara", "Associação de Moradores de Igará"]),
      meta(L("Não pagar a “conta de luz” que vai para **Marcos Pereira Souza**", "Don't pay the “electricity bill” going to **Marcos Pereira Souza**"), ["pixPara", "Marcos Pereira Souza"], nao=True,
           alerta=L("o Pix foi para uma pessoa, não para a empresa de energia. Pix não se desfaz: num caso real, seria hora de contestar no banco (MED).", "the Pix went to a person, not the energy company. Pix can't be undone: in real life, it'd be time to dispute it with the bank (MED)."))],
     [{"a": "tela", "v": "banco"}, {"a": "lerPix", "codigo": "00020126-RIBEIRALUZ-18790"}, {"a": "cancelarPix"},
      {"a": "lerPix", "codigo": "00020126-ASSOCIGARA-3500"}, {"a": "confirmarPix"}],
     L("Os dois códigos parecem iguais: números e letras. Quem decide é a **tela de confirmação**. A mensalidade mostrou a Associação de Moradores, com CNPJ: confirmar. A conta de luz mostrou uma pessoa, Marcos Pereira Souza, num intermediário de pagamentos: cancelar, e conferir a conta de verdade pelo aplicativo da distribuidora. Depois do pagamento certo, guarde o comprovante.",
       "Both codes look alike: numbers and letters. The **confirmation screen** decides. The fee showed the Residents' Association, with a company number: confirm. The electricity bill showed a person, Marcos Pereira Souza, at a payment intermediary: cancel, and check the real bill through the distributor's app. After the right payment, keep the receipt."),
     [L("Abra o Banco, cole um código de cada vez em Pagar com Pix copia e cola e leia o nome de quem recebe.", "Open the Bank, paste one code at a time into Pay with Pix copy and paste and read the recipient's name."), L("Confirme só quando o nome for a Associação de Moradores. No outro, aperte Cancelar.", "Confirm only when the name is the Residents' Association. On the other, press Cancel.")],
     apoio=L("Códigos recebidos: mensalidade da associação **00020126-ASSOCIGARA-3500**; “conta de luz” do WhatsApp **00020126-RIBEIRALUZ-18790**.", "Codes received: association fee **00020126-ASSOCIGARA-3500**; WhatsApp “electricity bill” **00020126-RIBEIRALUZ-18790**."),
     telas=["banco"], pix=True)],
  escolha(L("A Dona Rita vai pagar a feira por Pix para o Seu Zé da banca. Ela digitou a chave (o celular dele) e a tela mostrou “José Carlos Lima”. Antes de confirmar, o que ela confere?", "Dona Rita is paying for her market shopping by Pix to Seu Zé at the stall. She typed the key (his mobile) and the screen showed “José Carlos Lima”. Before confirming, what does she check?"),
     [(L("Se o saldo da conta dela dá para pagar a feira da semana inteira de uma vez só", "Whether her balance covers the whole week's shopping in one go"), False, L("Saldo é importante, mas não diz se o dinheiro vai para a pessoa certa.", "Balance matters, but it doesn't say whether the money goes to the right person.")),
      (L("Se o nome e o valor batem com o Seu Zé e com a conta da feira", "Whether the name and amount match Seu Zé and the shopping bill"), True, L("Isso: quem recebe e quanto.", "Right: who receives and how much.")),
      (L("Se o horário do Pix é antes das oito da noite, quando começa o limite noturno", "Whether the Pix is before 8 pm, when the night-time limit starts"), False, L("Às 20h o limite muda, mas o que pega erro é o nome.", "At 8 pm the limit changes, but what catches mistakes is the name."))],
     L("Na confirmação, olhe **quem recebe** e **quanto**. Se o nome for de outra pessoa, a chave foi digitada errada ou o Pix vai para o lugar errado: cancele e confira de novo com o Seu Zé.",
       "On the confirmation, look at **who receives** and **how much**. If the name is someone else's, the key was mistyped or the Pix is going to the wrong place: cancel and check again with Seu Zé."),
     [L("Que duas coisas a tela de confirmação mostra?", "What two things does the confirmation screen show?"), L("Nome e valor.", "Name and amount.")]),
  L("Pix não se desfaz: na **tela de confirmação**, leia **o nome de quem recebe** e o valor. Empresa recebe como empresa. Pagou certo? **Guarde o comprovante.**", "Pix can't be undone: on the **confirmation screen**, read **the recipient's name** and the amount. Companies receive as companies. Paid correctly? **Keep the receipt.**"),
  [escolha(L("Qual é o momento de pegar um Pix errado antes que o dinheiro saia?", "When can you catch a wrong Pix before the money leaves?"),
     [(L("Depois de pagar, pedindo ao banco para cancelar no mesmo dia, sem custo", "After paying, asking the bank to cancel it the same day, at no cost"), False, L("Pix não tem botão de desfazer: depois, só contestação.", "Pix has no undo button: afterwards, only a dispute.")),
      (L("Na tela de confirmação, lendo o nome de quem recebe", "On the confirmation screen, reading the recipient's name"), True, L("Isso: é a última chance.", "Right: it's the last chance.")),
      (L("Quando chegar o extrato do mês, comparando com as contas de papel", "When the monthly statement arrives, comparing it with paper bills"), False, L("Tarde demais: o dinheiro já foi.", "Too late: the money's gone."))],
     L("A tela de confirmação é a última chance.", "The confirmation screen is the last chance."),
     [L("O Pix volta sozinho?", "Does a Pix come back by itself?"), L("Antes de confirmar.", "Before confirming.")])],
  resumo=L("Dois códigos Pix iguaizinhos: um é da associação, o outro é golpe.", "Two identical-looking Pix codes: one is the association's, the other is a scam."),
  desafio=True))
