# Acessibilidade · Capybara.digital

Meta: WCAG 2.2 nível AA, no jogo, nas aulas, na ementa e na página 404. O público é quem está começando no computador e no celular, muitas vezes com mais idade e pouca prática: letra grande, alvos grandes e nenhuma pressa fazem parte do desenho, não são um modo à parte.

## Testes automáticos (rodam no CI em todo pull request)

- `testes/acessibilidade.mjs`: axe-core com as regras WCAG 2.0, 2.1 e 2.2 (A e AA) e boas práticas, no computador (1280 × 900), no iPhone 13 e em 320 px, em português e inglês, com e sem animação. Telas: início com o mapa da vila, ajustes, mundo, caderno, selos, certificado, revisão, "Já sei um pouco", projeto final (abertura e primeiro passo), feira fechada, aulas, ementa, 404, cada tipo de pergunta (antes, com aviso e com acerto) e os **nove aparelhos simulados**. Também confere rolagem lateral e alvos de toque de pelo menos 24 px. Resultado atual: 213 telas, zero problemas.
- `testes/ementa.mjs`: o mesmo axe na ementa, com a pergunta de exemplo jogada até o fim, e nenhum arquivo faltando.
- `testes/jogo.mjs`: joga o curso inteiro também no celular e confere que não há rolagem lateral.

## O que o jogo faz

- **Tudo pelo teclado**, inclusive os aparelhos simulados: nos arquivos, Enter abre, Delete apaga, Ctrl+C/X/V copiam e colam, e o menu do botão direito também abre por toque longo no celular. A planilha, o caminho da pasta e a tela do celular, que rolam, recebem foco.
- **Nada depende só de cor**: metas feitas, de cuidado e a fazer têm texto escondido para leitor de tela ("feito", "cuidado", "a fazer") e símbolo; erros e acertos têm título em texto.
- **As falas da Capybara** ficam num `role="status"`: o leitor de tela ouve mesmo quando, no celular, o balão está recolhido para não cobrir os botões. Metas cumpridas no laboratório são anunciadas.
- **Ajustes guardados no navegador**: texto maior, contraste alto, menos movimento (também segue o "reduzir movimento" do sistema), sons e métricas anônimas.
- **Sem limite de tempo**, sem ranking e sem perder nada por ficar dias sem jogar. "Recomeçar" zera o aparelho quantas vezes a pessoa quiser.
- **Linguagem simples**: frases curtas, as palavras novas de cada caso explicadas na hora ("Palavras do caso") e a explicação de cada alternativa.
- **Fontes legíveis e locais**: Atkinson Hyperlegible no texto, Fraunces nos títulos e Courier Prime nos endereços e códigos.
- **Aulas sem JavaScript** (`aulas/`): o conteúdo de cada mundo em HTML puro, para quem usa leitor de tela, navegador antigo ou internet fraca.
- Imagens decorativas com `alt=""`; o mapa da vila tem descrição em texto, e cada lugar tem nome, parte e situação em texto.

## O que ainda falta

Os testes automáticos pegam boa parte dos problemas, mas não todos. Antes de declarar conformidade total, o jogo precisa ser testado por pessoas do público (inclusive idosas e com baixa visão) e com leitores de tela de verdade (NVDA, VoiceOver no iPhone e TalkBack no Android). Encontrou uma barreira? Abra uma issue contando o aparelho, o navegador e a tela.
