# Assets de UI e importação

**Escopo e validação:** siga [Roblox Core](../../SKILL.md). Recomendações de layout e acabamento são condicionais; prévias, interações, simulador, envio de assets e runtime exigem autorização correspondente. Em leitura ou planejamento, use evidências disponíveis e indique verificações pendentes; não crie prévias/instrumentação nem altere arquivos por rotina.

## Seleção

- Preserve o conjunto de ícones e a linguagem de arte existentes. Procure primeiro no inventário do projeto ou nos IDs já usados. Quando o usuário fornecer uma pasta local para o trabalho, abra a pasta antes de desenhar substitutos. Procure pelo significado e por sinônimos, compare os candidatos e selecione apenas os arquivos necessários. Leia a licença se houver. Se arranjo ou permissão impedir o uso, informe o que foi encontrado e a limitação. Compare a silhueta e o peso no tamanho final. Mantenha ícones relacionados da mesma família.
- Em Escave a Praia, o Free Icon Pack v3.1 (Basic), quando fornecido pelo usuário, tem famílias de mochila e pá. Prefira variantes compatíveis entre si e com o fundo da tela. Registre arquivo escolhido, componente e estado de integração. Por exemplo, mochila → PNG selecionado → `ImageLabel` no cartão → aguarda autorização para importar.
- Se faltar arte adequada e houver uma ferramenta de geração de imagens disponível, gere arte original para aquele componente e a linguagem visual do jogo. Defina assunto, silhueta, proporção e espaço livre ao redor. Para ícones e peças isoladas, use PNG com transparência quando apropriado. Preserve o texto como UI nativa. Confira o recorte de alpha e o tamanho aparente da silhueta no componente final, sobre fundos claros e escuros. Salve a imagem no local de trabalho indicado.
- Evite emojis decorativos por padrão; preserve a identidade do jogo e preferências explícitas do usuário. Para uma ação simples enquanto a imagem não estiver disponível, use texto claro ou um símbolo tipográfico funcional, como + para expandir. Um símbolo pode acompanhar texto quando a ação precisar ser inequívoca.

## Gerenciador de Ativos do Roblox Studio

1. Confirme a experiência alvo e o proprietário pertinente. Abra **Gerenciador de Ativos** em **Janela** ou **Início**, confira o inventário do projeto, conta ou grupo e busque se já existe um asset utilizável.
2. Quando o envio estiver autorizado, use **Importar ativos** para selecionar os arquivos locais escolhidos. Confira os nomes, destino e estado da importação. Se esta etapa depender de uma ação manual, deixe os arquivos preparados e indique a ação exata no Studio. Referências de arquivo local podem servir para preparar a arte, enquanto o uso no jogo depende do asset Roblox.
3. No ativo de imagem correto, use **Copiar ID do Ativo** e configure `ImageLabel.Image` ou `ImageButton.Image` com o ID retornado no formato apropriado, geralmente `rbxassetid://...`. Use o ID real do conteúdo de imagem e preserve a proporção com o modo de escala adequado.
4. Confira se a imagem carrega na experiência e se conta ou grupo têm acesso. Distinga arquivo preparado, envio feito, moderação pendente e carregamento observado. Em fila de moderação ou sem acesso, preserve rótulos e funcionalidade até o asset carregar. Reaproveite IDs existentes para evitar importações duplicadas.

Quando houver bom candidato local e o envio ainda estiver pendente, deixe uma cópia de trabalho preparada, com nome claro e configuração do `ImageLabel` ou `ImageButton`. Mostre uma referência visual local se precisar avaliar o resultado. Mantenha a UI funcional com texto ou um asset já utilizável, documentando o estado provisório. Evite desenhar um ícone representativo com vários Frames como substituição automática de um PNG adequado. Formas nativas continuam úteis para barras, divisores, estados e geometria simples.

Um caminho local permitido para seleção é distinto da autorização de envio. Siga a autorização do pedido para alterar o inventário ou compartilhar assets. Em testes de skill sem envio, verifique os arquivos escolhidos, o estado de espera e o ponto de integração, sem inventar IDs.

Consulte [Gerenciador de Ativos](https://create.roblox.com/docs/pt-br/projects/assets/manager), [Importador](https://create.roblox.com/docs/studio/importer) e [Assets Roblox](https://create.roblox.com/docs/projects/assets).
