# Capybara.digital: revisão de especialista do conteúdo (26/12/2026)

Revisão das 36 missões (ferramentas/ato1.py … ato4.py) e do projeto final (ferramentas/projeto_final.py), feita com olhar de inclusão digital de adultos e idosos. Conferi fatos (com busca na web quando o assunto pode ter mudado), pedagogia, segurança, coerência entre enunciado, alternativas, explicação e metas do laboratório, a equivalência PT/EN e os domínios usados.

As correções foram feitas direto nos .py, sem mexer em JS, CSS ou arte, mantendo ids, metas válidas e as somas do projeto final (100 = 20/30/30/20). Nada foi commitado.

**Testes, na raiz do repositório, depois das mudanças**
- `python3 ferramentas/gerar_conteudo.py`: 12 mundos, 36 missões, 486 KB.
- `node testes/laboratorio.mjs`: 41 laboratórios conferidos (cenário inicial, metas e solução). O motor também foi testado.
- `python3 ferramentas/conferir_respostas.py`: 83 perguntas. A certa está em A em 34%, em B em 35% e em C em 31%. Ela é a opção mais longa em 17% (PT) e 17% (EN). Passou.
- `node testes/jogo.mjs http://localhost:8811/`: 64 verificações certas, 0 falhas. Sem argumento, o teste procura a porta 8765. Passei a 8811, onde o servidor estava rodando.

---

## Correções

### 1. Domínios: nenhum endereço real de terceiros (todas as missões com sites e e-mails)
**Estava:** domínios fictícios em finais reais, que alguém pode registrar ou já ter registrado: cadastro.site, formularios-gratis.net, premio-celular.click, vacina-agendamento.online, clinicavacinar.com.br, promocao-natal.net, atualizacao-cadastral.com, bancodopovo.com.br, bancodopovo-seguranca.top, farmaciaigara.com.br, correioigara.com.br, igara.org, mailrapido.top, provedorantigo.com, contaprata-rapida.com, contacidada-igara.com.br, igara-beneficio.com, entregaagil-taxa.site, noticias-urgentes-agora.top, jornaldoribeira.com.br, checaai.org.br, vpn-turbo-gratis.com, aguaigara-aviso.top, auxilio500.online, feira-igara.inscricao.shop, feirasdonorte.blog e buscai.com.br.
**Ficou:**
- Os endereços de fora da vila terminam em **.exemplo** (igara-gov.cadastro.exemplo, formularios-gratis.exemplo, checaai.exemplo, jornaldoribeira.exemplo, buscai.exemplo etc.).
- Os e-mails de pessoas da vila foram para **correio.igara.net** (por exemplo, associacao@correio.igara.net e ana.secretaria@correio.igara.net).
- São 29 domínios trocados em cerca de 170 ocorrências, com metas e soluções ajustadas junto.
- Os textos que citavam o final antigo também mudaram: “termina em .online”, “termina em “.com””, “cadastro.site, que qualquer pessoa pode registrar”.
- Todos os laboratórios de navegador ganharam `"motor": "buscai.exemplo"`. Sem isso, valeria o padrão do JS, que é buscai.com.br.

### 2. O jogo agora explica o .exemplo (m03a)
**Estava:** nada avisava. Quem está aprendendo poderia achar que sites de verdade terminam em .exemplo.
**Ficou:** um parêntese na ideia, em PT e EN: “No jogo, os sites inventados que não são da vila terminam em .exemplo, um final que não existe na internet de verdade… Na vida real, o golpe usa finais comuns, como .com, .net ou .site.”

### 3. Marca real de banco (m03a, transferência)
**Estava:** “bancodobrasil.com.br.promocao-natal.net”, e a Jaci era “cliente do Banco do Brasil”. O exercício usava uma marca real.
**Ficou:** o banco fictício do jogo, **Banco Ribeira** (endereço bancoribeira.exemplo), e o link falso bancoribeira.promocao-natal.exemplo. A alternativa errada passou de “o nome completo do banco e o .com.br aparecem no começo” para “o nome do banco, igualzinho, aparece logo no começo”.

### 4. Nome real de programa público usado como banco (m04a)
**Estava:** “Banco do Povo”, nome de programas públicos reais de microcrédito, no e-mail falso e no verdadeiro.
**Ficou:** “Banco Ribeira” no nome exibido, na ideia e na explicação, em PT e EN.

### 5. Celular Seguro (m01c: ideia, ordenar e explicação)
**Estava:**
- “O alerta do Celular Seguro bloqueia, de uma vez, linha, aparelho e aplicativos dos bancos parceiros.”
- “O Celular Seguro só funciona se o aparelho e as pessoas de confiança tiverem sido cadastrados antes.”
- O alerta seria dado “pelo site ou app gov.br de outra pessoa”.

**Ficou:**
- O alerta avisa a operadora e os bancos parceiros, que bloqueiam a linha e o acesso às contas. O aparelho só é bloqueado no modo “bloqueio total”; o “modo recuperação” mantém o IMEI ativo.
- Para outra pessoa dar o alerta por você, ela precisa ter sido cadastrada **antes** como pessoa de confiança. O próprio aparelho pode ser cadastrado depois, mas o ideal é fazer hoje.
- A dona do celular dá o alerta entrando com a **própria** conta gov.br no site do Celular Seguro.
- Sobre o boletim: “o banco e a operadora costumam pedir” passou para “podem pedir”.

**Fonte:** O Liberal, 22/12/2026, “Vai viajar nas férias? Veja como usar plataforma do governo…” (descreve os modos Recuperação e Bloqueio Total, o cadastro prévio não obrigatório e as pessoas de confiança). Manual do usuário do Celular Seguro (gov.br/mj).

### 6. Bateria removível (m01c)
**Estava:** “Arrancar a bateria ou desligar à força é o último recurso.” Quase nenhum celular atual tem bateria removível.
**Ficou:** “Reinicie (segure o botão de ligar e escolha Reiniciar). Forçar o desligamento é o último recurso.”

### 7. Onde ficam os downloads no celular (m02a: ideia e transferência)
**Estava:** “Arquivos › Downloads (no iPhone, em Arquivos › Downloads também)”.
**Ficou:**
- No Android: aplicativo **Arquivos**, ou **Meus arquivos** em alguns aparelhos (Samsung), pasta Downloads.
- No iPhone: app **Arquivos**, pasta Downloads, dentro do iCloud Drive ou de “No meu iPhone”.
- Fotos de mensagens vão para a Galeria; no iPhone, para o app Fotos, se o salvamento estiver ligado.

### 8. Pen drive “apaga em um ano” (m02c, porquê de uma alternativa errada)
**Estava:** “Não é assim que funciona.” É absoluto demais: memória flash pode, sim, falhar com os anos.
**Ficou:** “Pen drive não apaga em um ano; ele pode falhar com o tempo, mas o risco principal aqui é ter uma cópia só.”

### 9. Vacina “quadrivalente” (m03b, página da clínica)
**Estava:** “Vacina da gripe quadrivalente: R$ 120.” A OMS deixou de recomendar a cepa B/Yamagata, e a composição trivalente virou o padrão a partir de 2025. O detalhe envelhece mal e não ajuda a lição.
**Ficou:** “Vacina da gripe: R$ 120.”

### 10. `site:` não tira anúncio (m03b: ordenar, explicação do laboratório e revisão)
**Estava:** “site:gov.br deixa só páginas de governo, sem anúncio” e “com site:gov.br, sumiram a clínica e o anúncio”. Só que o próprio laboratório continua mostrando o anúncio na busca com site:gov.br (R_ANUNCIO). Também é assim nos buscadores de verdade.
**Ficou:**
- “sumiu a clínica particular. O anúncio continuou no topo, porque o site: filtra os resultados, não os anúncios: por isso a etiqueta Patrocinado ainda precisa ser lida.”
- O mesmo ajuste no ordenar e no porquê da revisão.

### 11. Cadeado (m03b, ideia)
**Estava:** “o cadeado ao lado do endereço”.
**Ficou:** foi acrescentado “(alguns navegadores, como o Chrome, trocaram por outro ícone)”, porque desde 2023 o Chrome não mostra o cadeado. Atende o que a revisão anterior pedia no plano.

### 12. Janela anônima e arquivos baixados (m03c: ideia e explicação do classificar)
**Estava:** a ideia não dizia que os arquivos baixados ficam no computador. No telecentro, um PDF com CPF esquecido em Downloads é o risco real.
**Ficou:** “Mas o que você baixa continua no computador: apague de Downloads antes de sair.” Também na explicação do classificar, em PT e EN.

### 13. Resultado incoerente com `site:gov.br` (m11c, laboratório)
**Estava:** a busca com site:gov.br trazia “igara.gov.br.auxilio500…”, um endereço que **não** termina em gov.br. A explicação dizia que ele “some”.
**Ficou:** esse resultado saiu da busca com site:gov.br e continua só na busca sem filtro. A meta “não entrar” segue válida.

### 14. Níveis da conta gov.br (m09a: ideia, página simulada, classificar, explicação e pista)
**Estava:**
- Ouro = “reconhecimento facial com a foto da CNH ou da Carteira de Identidade Nacional”.
- Prata = “facial com a base do governo”.
- “Desde 2026, o reconhecimento facial é pedido para subir de nível…”, uma data que não confirmei.

**Ficou:**
- **Prata:** facial no app comparado com a foto da **CNH**, ou internet banking de banco credenciado.
- **Ouro:** facial comparado com a **biometria da Justiça Eleitoral**, leitura do **QR Code da Carteira de Identidade Nacional** pelo app, ou certificado digital.
- O item do classificar ficou “Leitura do QR Code da CIN” (ouro) e “facial comparado com a foto da CNH” (prata).
- A data foi retirada.

**Fontes:** Diário do Nordeste, “IRPF 2026: como elevar a conta gov.br para prata e ouro” (bronze para prata pela CNH ou banco; ouro pelo TSE, certificado ou QR Code da CIN). Diário do Comércio, 21/03/2024, “Veja como funciona novo reconhecimento facial para ter nível prata ou ouro no gov.br”. Tecnoblog, “Carteira de Identidade Nacional libera conta gov.br Ouro”.

### 15. “Prova de vida” (m09a, transferência)
**Estava:** o primo oferecia “fazer a prova de vida do INSS”. Desde 2023 o próprio INSS faz a prova de vida, cruzando dados, e só chama o beneficiário se faltar informação. “Prova de vida” também virou isca de golpe.
**Ficou:** “passa sua senha que eu tiro o extrato do seu benefício no Meu INSS para você”. A alternativa errada também mudou.

### 16. MED e botão de contestação (m10b: ideia e transferência)
**Estava:** “o banco analisa em até 7 dias e, se for golpe, o dinheiro pode voltar em até 11 dias, quando ainda houver saldo”. Faltavam o prazo para pedir e o MED 2.0. Uma alternativa errada dizia “o MED devolve qualquer Pix… em até 11 dias”.
**Ficou:**
- O botão de contestação é obrigatório desde 1/10/2025.
- O banco do golpista bloqueia o que houver na conta. A análise leva até 7 dias, e a devolução sai em até 11 dias **depois da contestação**.
- Desde fevereiro de 2026, o MED rastreia o dinheiro passado para outras contas, mas a devolução **não é garantida**.
- Dá para pedir **até 80 dias** depois do Pix, mas quanto antes, melhor.
- Cobre só golpe, fraude ou coação.
- A alternativa errada perdeu o “em até 11 dias”, para não ensinar um número fora do contexto.

**Fontes:**
- Agência Gov, 09/2025, “Pix terá botão de contestação” (7 dias de análise, 11 dias para a devolução, casos cobertos e não cobertos).
- Agência Brasil, 01/09/2026, “Nova regra do Pix amplia prazo para contestar golpe”. Diz que a vítima tem 80 dias, que o rastreamento do MED 2.0 existe desde fevereiro de 2026 e cita a IN BCB 766.
- Tecnoblog, “Botão para contestar Pix passa a ser obrigatório”.

**Conferido e mantido:** limite noturno das 20h às 6h, padrão de R$ 1.000, pedido de aumento com prazo mínimo de 24 horas (Resolução BCB nº 142/2021).

### 17. Comunicação de vazamento pela LGPD (m07c, ideia)
**Estava:** “Se dados de muita gente vazaram, a organização deve comunicar…”. A lei não fala em quantidade.
**Ficou:** “Se o vazamento puder causar risco ou dano às pessoas, a organização responsável pelos dados deve comunicar a ANPD e os afetados.”
**Fonte:** LGPD, Lei 13.709/2018, art. 48.

### 18. O que a IA guarda das conversas (m12c, ideia)
**Estava:** “pode ficar guardado e ser lido para melhorar o sistema”. É vago.
**Ficou:** “fica guardado na empresa por um tempo, e muitas usam as conversas para treinar o sistema (às vezes com pessoas revisando trechos), a não ser que você desligue isso nos ajustes.” A regra prática (não colar CPF, senha, exames) continua.

### 19. CPF válido nos exemplos (m05c e m12c)
**Estava:** CPF 123.456.789-09 para o Seu Tonho (m05c) e para a Dona Lurdes (m12c). Os dígitos verificadores são válidos.
**Ficou:**
- Seu Tonho: 317.482.096-15, o mesmo do m09b. Os dígitos verificadores não fecham, então não pode ser de ninguém.
- Dona Lurdes: 284.615.903-71, também com dígitos que não fecham.
- As regex do laboratório aceitam os dois formatos.

### 20. Os dados do Seu Tonho mudavam de missão para missão (m05c, m08c, m09b)
**Estava:**
- Nome: “Antônio Ferreira” no m05b e m05c, “Antonio Pereira da Silva” no m09b.
- Celular: (75) 99812-3344 no m05c, (77) no m08c e no m09b. O exemplo do campo também usava (77).

**Ficou:** Antônio Ferreira, CPF 317.482.096-15, celular (75) 99812-3344 em todas. O exemplo do campo passou para (75) 90000-0000.

### 21. Antivírus (m10c, ideia)
**Estava:** “Isso protege mais que antivírus.” É uma comparação categórica sem fonte.
**Ficou:** “É a proteção mais importante; antivírus, se você usar, é um complemento.” Isso bate com o que o CERT.br orienta: manter tudo atualizado e usar a loja oficial.

### 22. O que eu conferi e mantive (sem mudança)
- **gov.br:** a assinatura eletrônica pede prata ou ouro, tem base na Lei 14.063/2020 e se confere em validar.iti.gov.br. A conta e todos os níveis são gratuitos.
- **Senhas:** NIST SP 800-63B-4 (agosto de 2025): 15 ou mais caracteres para senha usada sozinha, sem obrigar símbolo nem troca periódica, e recusa de senha vazada.
- **Duas etapas e WhatsApp:** passkey resiste a site falso; o PIN de duas etapas do WhatsApp tem 6 dígitos.
- **Registrato:** é do Banco Central, gratuito, e precisa de conta gov.br.
- **Meu INSS:** permite bloquear e desbloquear o benefício para empréstimo consignado.
- **Anexos e tamanhos:** limite de 25 MB no Gmail; KB, MB e GB em base mil, com a nota sobre 1.024.
- **Leitores de tela:** TalkBack no Android, VoiceOver no iPhone.
- **Golpes e verificação:** voz clonada a partir de poucos segundos de áudio, palavra-código da família e o método SIFT.
- **Tarifa social de água (m12c):** os critérios fictícios (CadÚnico com renda até meio salário mínimo por pessoa, ou BPC) seguem a Lei 14.898/2024.

---

## O que ainda considero fraco

1. **Telefones com cara de real.** Há números como +55 11 9 4821-0077, +55 71 99412-0377, (75) 3300-1200 e 0800 555 0101. O Brasil não reserva uma faixa de números para ficção, e um aluno pode ligar ou mandar mensagem para alguém de verdade. Sugestão: deixar visível que é fictício, por exemplo com DDD 00 (“(00) 90000-0000”). Para isso, a tela do celular precisa aceitar o formato.
2. **O JS ainda usa domínios reais.** O laboratorio.js (texto de ajuda “igara.gov.br.cadastro-online.site”) e o padrão `motor: 'buscai.com.br'` em lab-modelos.js estão fora do que eu podia alterar. Os cenários agora definem o motor, mas convém trocar também no JS.
3. **O ".exemplo" tira um pouco do realismo.** A lição de ler o domínio de trás para a frente continua igual, e um parêntese explica o final no m03a. Mesmo assim, valeria um exercício extra com finais reais (.com, .net, .site) só em texto, sem link, para a pessoa treinar com o que vai ver na rua.
4. **Pistas que entregam a resposta.** Em vários laboratórios, a segunda pista dá a solução inteira (“digite =SOMA(B2:B5)”, “renomeie para 2026-12-rg-antonio.pdf”). Para quem trava, pode ser bom. Ainda assim, uma pista intermediária que lembre o conceito, sem dar a ação, deixaria mais espaço para a pessoa pensar.
5. **A transferência às vezes repete o mesmo caso.** No m05c e no m09b, o caso novo é quase igual ao laboratório (asterisco, formulário). Seria mais forte mudar de contexto: um formulário de banco, um cadastro de farmácia.
6. **Datas que vão envelhecer.** O botão de contestação (desde 1/10/2025), o MED 2.0 (desde 2026), o prazo de 80 dias, a NIST de 2025, o limite de 25 MB do Gmail e o fluxo dos níveis gov.br. Sugiro uma revisão anual destes pontos, de preferência em janeiro.
7. **Celular Seguro.** O conteúdo não diz que o alerta precisa de conta gov.br e que pode ser dado pelo app Celular Seguro BR. Também simplifica os dois modos (recuperação e bloqueio total). Para quem nunca usou, um laboratório próprio de cadastro preventivo (aparelho e pessoas de confiança) ajudaria mais do que a explicação.
8. **Wi-Fi público.** A regra “banco e senha só nos dados móveis” é prudente e fácil de lembrar. O site com HTTPS já protege boa parte do tráfego, e o risco maior hoje é a rede falsa com o mesmo nome. Vale mencionar “desconfie de rede aberta com nome parecido com o oficial”.
9. **Acessibilidade do próprio conteúdo.** Algumas ideias têm 6 a 8 itens num bloco só (m01c, m03b, m03c), o que é muito para quem está começando. O ideal seria dividir em dois cartões ou passar os “cuidados extras” para a regra do diário.
10. **Pix e boleto.** O m09c ensina a ler o nome do recebedor, mas não fala do boleto falso de papel ou PDF (código de barras adulterado, beneficiário diferente na tela do banco), um golpe muito comum com idosos. Cabe uma transferência ou revisão sobre isso.
