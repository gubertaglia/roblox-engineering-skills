# Direção visual para Game UI

**Escopo e validação:** siga [Roblox Core](../../SKILL.md). Recomendações de layout e acabamento são condicionais; prévias, interações, simulador, envio de assets e runtime exigem autorização correspondente. Em leitura ou planejamento, use evidências disponíveis e indique verificações pendentes; não crie prévias/instrumentação nem altere arquivos por rotina.

## Comece pela tarefa do jogador

Determine o que a tela precisa comunicar de imediato, o que o jogador pode explorar depois e quando ela divide espaço com gameplay. Um HUD de combate deve sobreviver à leitura rápida em movimento. Um inventário dá espaço para comparar itens, consultar capacidade e agir sobre a seleção. Uma tela de configuração pede agrupamento e legibilidade durante leitura mais longa.

Priorize as instruções visuais explícitas. Em seguida, consulte as referências escolhidas pelo usuário e, depois, as telas e a arte do projeto. Use a mesma linguagem visual quando o pedido for acrescentar uma tela ao jogo. Em polimento, parta da composição e dos componentes existentes para localizar o que precisa mudar. Na implementação a partir de uma imagem, extraia composição, hierarquia e acabamentos e esclareça quais elementos devem ser preservados se houver conflito com o projeto.

Defina as seguintes decisões antes de construir.

- A ação principal e os dois ou três elementos que precisam de mais destaque.
- A linguagem visual em decisões observáveis, como paleta, contraste, peso tipográfico, densidade, geometria e estilo de ícones.
- O arranjo quando houver pouco espaço. Por exemplo, uma grade perde colunas e o detalhe abre em uma área separada, com a seleção preservada.

## Use identidade com propósito

- Reaproveite tokens, folhas de estilo e componentes do jogo na fonte que o projeto já usa. Em UI nova, concentre as decisões que realmente se repetem, como cores de superfície, espaçamento, tipo e estados. Uma pequena tela pode resolver isso com valores compartilhados no módulo existente.
- Dê a cada bloco uma função. Use espaçamento para agrupar, alinhamento para facilitar leitura e contraste de valor, peso e tamanho para mostrar prioridade. Em HUDs, deixe livre o que o jogador precisa enxergar do mundo.
- Use elementos da arte do jogo onde ajudam o reconhecimento. Um inventário de escavação pode destacar a silhueta e a raridade de cada achado, com superfícies e ícones no estilo dos equipamentos do jogo.
- Use sombra, contorno, brilho e gradiente quando melhorarem separação, foco ou leitura sobre o cenário. Veja o resultado no fundo efetivo e nos estados de interação. Use formas, texto ou ícone em conjunto com cor para sinais importantes.
- Use assets do projeto ou fontes permitidas para aquele uso. Evite IDs inventados. Quando faltar um asset, use uma alternativa nativa funcional e indique a substituição necessária quando ela afetar o resultado.

## Cor por função

- Parta das cores existentes e nomeie seus papéis. Separe superfície principal e secundária, texto principal e auxiliar, destaque, foco, seleção, aviso e erro. Reuse valores para elementos com o mesmo papel. Use o destaque mais intenso para a informação que o jogador precisa encontrar primeiro.
- Confira separadamente texto sobre sua superfície, controle sobre o painel e painel sobre o cenário. Um rótulo claro pode ter bom contraste e a ação ainda sumir quando o botão compartilha o tom do cabeçalho. Dê à ação uma cor própria da paleta. Nos gradientes, teste o ponto mais claro, o mais escuro e o trecho de menor contraste pertinente ao rótulo ou à borda. Para texto comum, use 4,5:1 como referência quando mensurável. Reforce estado e ação com rótulo, ícone ou forma.
- Em Escave a Praia, azul-petróleo pode sustentar o HUD e areia clara pode identificar a placa do objetivo. Um toque de âmbar chama atenção para a capacidade ou ação principal. Derive as cores do texto, dos ícones e dos contornos da superfície em que aparecem. Essa paleta é um exemplo do jogo, respeite a paleta do projeto alvo.

## Tipografia e legibilidade

- Escolha família e pesos que combinem com o jogo e mantenham leitura no menor tamanho. Defina papéis consistentes para valor, rótulo, instrução e ação. Em um HUD, o valor principal e a instrução útil ganham peso em relação ao rótulo. Em menu, dê um título claro e espaços constantes entre opções. Em inventário, mantenha rótulos comparáveis entre células e mostre detalhes longos na região de detalhe.
- Teste frases longas, textos localizados e preferências de tamanho ampliado. Ajuste largura, quebra ou altura, realoque a informação quando necessário e preserve o alvo de toque. Verifique a aparência considerando o tamanho do aparelho, além do zoom da prévia.

## Componha os espaços internos

- Distribua primeiro as áreas de conteúdo, ação e respiro de cada cartão. Compare padding, alinhamento, tamanhos relativos e espaços vazios no PC e no celular. Se uma ação ocupar uma parte desproporcional do cabeçalho no menor perfil, reduza a moldura visível, altere o arranjo ou adote um ícone adequado com rótulo acessível. Preserve a área de interação que o jogador precisa.
- Faça ações como `Recolher` e `Reabrir` reconhecíveis no primeiro olhar. Use peso e tamanho adequados ao menor perfil, padding equilibrado e contraste visível com o cabeçalho. Confira os dois rótulos e diferencie os estados de pressão e foco usando o mesmo vocabulário visual do jogo.
- Use a tipografia para ritmo e identidade. Experimente uma combinação deliberada de peso, tamanho e cor para os dados e títulos. Em um HUD, comunique o estado com o valor principal, deixe rótulos auxiliares mais discretos e confira que a diferença persiste nos tamanhos-alvo. Preserve espaço para conteúdo longo.
- Monte uma pequena paleta de superfícies, tinta, acentos e contornos antes de aplicar os efeitos. Quando a interface for estilizada, escolha pelo menos um componente de referência com uma silhueta e um acabamento que se leiam sobre o jogo. Compare duas opções de contraste ou espessura se o contorno ou o gradiente escolhido quase desaparecer no cenário.

## Acabamentos que melhoram a leitura

Quando houver autorização e valor para a decisão, faça uma comparação de acabamento em um componente representativo antes de replicar o estilo. Escolha a receita pelo efeito que a peça precisa produzir e confira o resultado no tamanho real.

| Efeito | Construção | O que conferir |
| --- | --- | --- |
| Painel separado do cenário | Considere `UIShadow` nativo em modo `Shape` quando disponível e adequado. Ajuste `BlurRadius` para suavidade, `Offset` para direção, `Spread` para extensão e `Transparency` para intensidade. Comece com sombra externa, atrás do painel quando for essa a intenção. Use `Inset` para profundidade interna, como um trilho rebaixado. | Verifique se a sombra aparece no pai correto. Compare céu claro, fundo escuro, menor tela, recorte do pai e `CanvasGroup`. Quando o recorte fizer parte do componente, coloque o efeito externo no contêiner que pode mostrá-lo e confira o empilhamento. |
| Texto destacado sobre gameplay | Considere `UIShadow.Mode = Text` onde o texto precisar ganhar separação, se compatível. Ajuste desfoque, deslocamento e transparência com o texto real. Combine com uma paleta legível. | Confira se o contorno da letra permanece nítido e se o efeito faz diferença sobre fundos variados. |
| Preenchimento com volume | Em uma barra ou cartão, aplique `UIGradient` linear no objeto do preenchimento. Use `ColorSequence` para dar variação de luz, `Rotation` para direção e `NumberSequence` para transparência quando precisar de um fade. A barra de XP do projeto tem o gradiente no `Fill`. | Teste a barra vazia, parcial e cheia. Evite perder leitura no trecho mais claro ou escuro. |
| Borda com luz própria | Coloque um `UIGradient` como filho de `UIStroke`. Use o gradiente da borda para dar luz em uma face e contraste na outra. Em um cartão ou botão com acabamento definido, teste este efeito junto da superfície. Faça a diferença de luminosidade entre os pontos da sequência aparecer no tamanho de uso. Use a cor base do traço de forma que preserve as cores esperadas da sequência. | Confira a separação no lado menos contrastante. Ajuste `Transparency`, `BorderStrokePosition`, `BorderOffset` e a espessura renderizada. Use `ScaledSize` na versão proporcional final. |
| Preenchimento de título ou valor | Use `UIGradient` como filho do `TextLabel` ou `TextButton` para variar a cor do texto. Use fundo transparente para um título independente e dê ao preenchimento uma cor base que preserve os tons esperados. | Confira a leitura no trecho de menor contraste. Reserve o efeito para títulos e valores em destaque e mantenha o corpo da descrição fácil de ler. |
| Contorno dos glifos | Coloque `UIStroke` com `ApplyStrokeMode = Contextual` no objeto de texto. Use uma espessura relativa à fonte em `ScaledSize` quando ela precisar acompanhar o texto. Para colorir só o traço, coloque o `UIGradient` dentro desse `UIStroke`. `Border` é o modo para desenhar a caixa do controle. | Verifique a nitidez dos glifos nos dois tamanhos. Use o peso adequado à fonte e evite animar continuamente a espessura. |
| Sombra com transição de tom | Coloque `UIGradient` dentro do `UIShadow` para um halo tonal ou uma sombra direcional. Ajuste também `Color`, `Transparency` e `BlurRadius` da sombra nativa. | Confirme suporte e renderização na versão alvo. Use uma sombra nativa de uma cor se o gradiente estiver indisponível ou reduzir a separação do fundo. |
| Luz localizada ou transição suave | Considere `Type` radial ou elíptico e ajuste a posição com o `Offset` relativo. Use `Scale` para a cobertura e `TileMode` se precisar controlar a repetição. Confira a disponibilidade dessas propriedades no Studio alvo. | Defina uma aparência compatível com gradiente linear ou cor sólida quando o recurso avançado não estiver disponível. Observe a posição da luz após o redimensionamento. |

Em cartões e botões estilizados, quando a borda cumpre a função de distinguir a peça, considere **4 px equivalentes na referência Full HD** como exemplo, calibrando à peça; use `ScaledSize` apenas quando a espessura precisar acompanhar a escala. Revise seu peso no menor perfil e recalcule se virar só um fio. Para criar profundidade com gradiente, compare o efeito ligado e desligado na mesma peça. Se a diferença de luz desaparecer na escala de uso, ajuste tons, direção ou cobertura, ou use uma cor sólida com separação mais clara. Considere `UIShadow` quando houver sombra no design e suporte adequado; preserve alternativas existentes quando mais simples ou compatíveis. Veja [as bases de conversão dos modificadores](propriedades-e-conversao.md) e [a composição de camadas e grupos](composicao-nativa.md).

Evite emojis decorativos por padrão; preserve a identidade do jogo e preferências explícitas do usuário. Para escolha de imagens, referências locais e importação, consulte [assets e importação](assets-e-importacao.md).

Leia [modificadores de aparência](https://create.roblox.com/docs/ui/appearance-modifiers), [UIShadow](https://create.roblox.com/docs/reference/engine/classes/UIShadow), [UIGradient](https://create.roblox.com/docs/reference/engine/classes/UIGradient), [UIStroke](https://create.roblox.com/docs/reference/engine/classes/UIStroke), [acessibilidade](https://create.roblox.com/docs/production/publishing/accessibility) e [referência de contraste](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html).

## Faça uma crítica que leve a uma ação

Procure hierarquia uniforme, decoração repetida, títulos que repetem o que já está visível, cartões que gastam espaço sem organizar informação, pouca diferença entre estados e tipografia difícil de ler. Antes de propor mudanças, identifique a tela e o estado em que o problema aparece. Descreva como ele dificulta a tarefa e proponha um ajuste localizado. Em polimento, preserve elementos que já orientam bem o jogador.

Compare com a mesma referência, estado e enquadramento quando possível. Uma aparência pode funcionar em uma apresentação isolada e perder contraste sobre gameplay claro ou movimentado.

Use o currículo da Roblox para orientar o design, o Impeccable para estruturar a crítica, a Roblox UI Skill para ampliar o repertório de componentes nativos e a Roblox GUI Reference para orientar comparações visuais. [currículo de design de UI da Roblox](https://create.roblox.com/docs/tutorials/curriculums/user-interface-design), [Impeccable](https://github.com/pbakaus/impeccable), [Roblox UI Skill](https://github.com/isaiahagi/roblox-ui-skill), [Roblox GUI Reference](https://github.com/V1yn1/roblox-gui-reference).
