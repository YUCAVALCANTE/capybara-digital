# Auditoria de UI/UX · Capybara.digital

Histórico das seis rodadas de crítica de interface e experiência que o jogo passou antes de ser aprovado, e das correções de engenharia que vieram depois. Cada rodada olhou o jogo inteiro no computador e no celular (390 px), com capturas de todas as telas e dos aparelhos simulados; as capturas de cada rodada ficam na pasta de arquivos do projeto, em `capybara-digital/critico/r1` … `r6`.

O critério foi sempre o mesmo: a pessoa que nunca usou um computador entende o que fazer, alcança os botões com o dedo, lê sem esforço e reconhece no jogo a tela que vai encontrar no aparelho de verdade.

## Rodada 1: arte, leitura e celular

- A anatomia dos bichos estava errada em pontos que o público nota (patas, focinho, proporções): a arte foi refeita.
- Os lugares da vila pareciam ícones soltos; viraram prédios com cara de lugar (telecentro, posto, banco), e a cena de abertura passou a ser o telecentro.
- Texto pequeno para o público: as telas de leitura cresceram (corpo e títulos maiores).
- No celular, o balão da Capybara cobria a pergunta.

Commit: "Arte refeita (anatomia, prédios, cena do telecentro, estante) e telas maiores para leitura".

## Rodada 2: aparelhos e telas de mundo

- Os aparelhos simulados pareciam formulários, não aparelhos: passaram a ser desenhados no papel do jogo, com moldura de monitor e de celular.
- No celular, o aparelho ficava abaixo da dobra: a lista de metas virou uma etiqueta que abre ao tocar, e o aparelho cabe na primeira tela.
- A tela do mundo era uma lista de cartões: virou a cena do lugar, com as missões como placas na trilha.
- O placar foi para a caderneta, e a Capybara foi sentar na barra de botões do celular.

Commit: "Rodada 2 do crítico".

## Rodada 3: estrutura de verdade

- No celular, a barra de baixo escondia o alvo da missão.
- Arquivos e e-mail não tinham a estrutura do Windows e do Gmail que a pessoa vai encontrar: ganharam barra de ferramentas, caminho da pasta, lista de mensagens e leitura.
- As 12 cenas dos lugares eram repetitivas: cada lugar ganhou composição própria.
- O prédio de Golpes usava um peixe que não lia como golpe.

Commit: "Rodada 3 do crítico". Depois: "Busca recolhida no celular".

## Rodada 4: janelas e detalhes

- As janelas não tinham controles (minimizar, maximizar, fechar) nem barra de endereço: ganharam.
- E-mail com avatar e prévia da mensagem, como no aparelho de verdade.
- No celular, a coluna de "Palavras do caso" quebrava o layout.
- O cadeado parecia um emoji: foi redesenhado no traço do jogo.
- No computador, as metas foram para a coluna do lado, para o aparelho caber inteiro na tela.

Commit: "Rodada 4 do crítico". Depois: "Cauda da Jaci em bandeira e Seu Tonho sentado".

## Rodada 5: cenas e toque

- O bilhete com o nome do mundo cobria a cena: desceu para baixo dela.
- A Jaci aparecia por cima do quati na estante.
- Os controles das janelas eram pequenos demais para o dedo.
- Toque e segure no celular passou a abrir o mesmo menu do botão direito (o iPhone não dispara `contextmenu`).
- Contraste das placas do mapa reforçado.

Commit: "Rodada 5 do crítico".

## Rodada 6: aprovado, com dez ajustes

A sexta rodada aprovou o jogo e pediu dez ajustes finais, todos feitos: palavras do caso certas em cada missão, um domínio único para a prefeitura da vila em todo o jogo, o mapa antes do placar na tela inicial, a paleta das cenas unificada, o prédio de Golpes refeito e as etiquetas do caso empilhadas no celular, entre outros.

Commits: "Ajustes da aprovação: palavras do caso certas, domínio único da vila, mapa antes do placar, paleta das cenas e prédio de Golpes" e "Etiquetas do caso empilhadas no celular".

## Depois da aprovação: correções que os testes automáticos acharam

Os testes de ponta a ponta (`testes/jogo.mjs`) e a auditoria com axe em todas as telas (`testes/acessibilidade.mjs`) acharam problemas que a revisão visual não mostrava. Todos foram corrigidos sem mudar o visual aprovado:

- **Celular e tablet**: a caixa invisível em volta da Capybara engolia o toque nos botões da barra ("Começar a missão", "Dica"). A caixa deixou de receber toques; só o balão e o bicho recebem.
- **"Já sei um pouco", revisão e projeto final no celular**: o balão ficava aberto por cima do botão de seguir. Agora essas telas usam a mesma Capybara da missão: só a cabeça na barra, com sinal de recado, e o balão abre ao tocar.
- **320 px no laboratório**: com três botões, a Dica ficava escondida atrás da Capybara. Em telas até 400 px, "Recomeçar" mostra só o símbolo ↺ (o nome continua para o leitor de tela).
- **Aparelhos**: títulos internos passaram de h3/h4 para h2/h3 (ordem dos títulos); o nome acessível dos arquivos repete o texto visível; o caminho da pasta, a grade da planilha e a tela do celular, que rolam, recebem foco pelo teclado.
- **Topo**: a marca Capybara.digital tinha 21 px de altura no celular; passou a ter alvo de 32 px.
- **Ementa**: ícones dos mundos que davam 404, botões de idioma apertados, rótulo "Pausar animação" sobreposto e topo que não cabia em 320 px.

Resultado atual: 36 missões e projeto final jogados de ponta a ponta (64 verificações), 213 telas auditadas com zero problemas no axe, ementa sem problemas em 12 combinações de tela, idioma e movimento.
