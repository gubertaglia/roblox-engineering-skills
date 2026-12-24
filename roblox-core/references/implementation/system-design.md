# Implementação e design de sistemas Roblox

Use quando criar uma funcionalidade, melhorar ou refatorar um sistema autorizado. As regras de escopo e validação do [núcleo](../../SKILL.md) prevalecem.

## Contratos antes de estrutura
- Identifique ação, estado de gameplay, proprietários e consumidores; descreva o que deve continuar funcionando. Aproveite serviços e controladores já existentes. Não crie camadas, módulos genéricos, frameworks, protocolos ou singleton por hábito.
- Localize scripts e seus contextos reais (Script, LocalScript, ModuleScript, RunContext e contêiner). Planeje inicialização, desconexão, respawn, entrada/saída de jogadores, streaming e lifecycle. Não presuma presença de instâncias que podem não estar replicadas; trate falhas e espera delimitada de acordo com o contrato.
- Separe estado autoritativo de apresentação. O servidor decide valores, direitos e transições compartilhadas; efeitos puramente cosméticos podem ser locais. Confirme remotes e validação, referências, frequência e custo de fan-out pertinentes em [segurança](../security/security-and-remote-contracts.md) e [distribuição de trabalho](../optimization/client-server-work-placement.md).
- Preserve tipagem, nomes e convenções do projeto. Use APIs nativas onde resolvem a tarefa de forma adequada; compare custo de manutenção e operação quando houver alternativa material. Não confunda menos linhas com maior desempenho.
- Para dependências, ownership, interfaces, estados intermediários, ordem de eventos e persistência, use [contratos](../architecture/contracts-state-and-architecture.md), [transições](../diagnostics/state-transitions.md) ou [persistência](../architecture/persistence-and-distributed-state.md), conforme o caso.

## Alteração e aceite
Implemente somente o alvo autorizado, por um caminho de edição. Preserve configurações/states existentes e casos de erro. Se houver várias soluções, compare as que realmente mudam a decisão e preserve qualidade/fidelidade acordadas. Um custo material ou concessão fora do escopo pede decisão, não aplicação silenciosa. Em planejamento, proponha interfaces, dados, responsabilidades, ordem de implantação, reversão e critérios de aceite quando relevantes, sem aplicar.

Revise consumidores, invariantes e caminhos vizinhos de maior risco; typecheck/lint e diff proporcionais. Planeje testes de acordo com N0–N4 e a autorização. Se um erro funcional não requer otimização ou auditoria universal, não amplie. Não afirme FPS, throughput, equivalência multiplayer ou compatibilidade visual sem a evidência correspondente.
