# Fontes — Roblox Core v3.0.0

## Migração e conferência documental de 2026-12-24
- Engenharia v2.6.0: https://github.com/gubertaglia/roblox-engineering-skills/tree/v2.6.0
- UI v1.4.0: origem histórica `roblox-ui-engineering@3d331397e12983aaef2e4c06a7b1ea5b5c88e5bd` (repositório independente não acessível no endereço original); consulte as [referências de UI incorporadas](roblox-core/references/ui/) e o [mapa de migração](MIGRATION_MAP.md).
- [Script Sync](https://create.roblox.com/docs/scripting/sync) — integração bidirecional e diretórios sincronizados.
- [UIStroke](https://create.roblox.com/docs/reference/engine/classes/UIStroke) e [StrokeSizingMode](https://create.roblox.com/docs/reference/engine/enums/StrokeSizingMode) — espessura fixa/relativa.
- [UIShadow](https://create.roblox.com/docs/reference/engine/classes/UIShadow) — propriedades e modos de sombra.
- [UIGradient](https://create.roblox.com/docs/reference/engine/classes/UIGradient) — tipos, escala, repetição.
- [Modificadores de aparência](https://create.roblox.com/docs/ui/appearance-modifiers) — recursos nativos.
A documentação foi consultada para os contratos acima; não comprova disponibilidade no Studio alvo nem execução de casos de teste. Outras referências herdadas mantêm fontes e devem ser verificadas sob demanda quando uma decisão depender de API/feature incerta.

## Histórico de fontes

# Fontes de referência e verificação — v2.6.0 (2026-11-24)

Estas páginas embasam o catálogo **condicional**; não garantem disponibilidade de APIs, habilidades Studio ou capacidades MCP na sessão do usuário. Sempre conferir versões, restrições de segurança e acesso real antes de executar.

## Arquitetura de Agent Skills — pesquisa para v1.7

- OpenAI, conceitos e ciclo de vida de skills: https://developers.openai.com/plugins/concepts/skills
- OpenAI, criação e uso de skills com MCP: https://developers.openai.com/plugins/build/skills
- OpenAI, `skill-creator` oficial: https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md
- OpenAI, `agents/openai.yaml` (metadata de produto): https://github.com/openai/skills/blob/main/skills/.system/skill-creator/references/openai_yaml.md
- OpenAI, decisões de design em modelos recentes: https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
- Padrão Agent Skills: https://agentskills.io/specification
- Anthropic, carregamento progressivo e segurança: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- OpenAI, exemplo de references condicionais: https://github.com/openai/skills/blob/main/skills/.curated/chatgpt-apps/SKILL.md
- OpenAI Agents SDK, contrato de escopo: https://github.com/openai/openai-agents-python/blob/main/.agents/skills/implementation-strategy/SKILL.md

**Critério adotado na v1.7:** menor contexto que ainda muda decisões, descrição de disparo discriminativa, instruções com condições de entrada claras e separação de evidência, escolha e permissão. Adoção desses critérios não comprova ganho empírico das skills.

## Integração Codex e Roblox

- OpenAI, skills/progressive disclosure: https://developers.openai.com/plugins/concepts/skills
- OpenAI, avaliação de skills: https://developers.openai.com/blog/eval-skills
- Roblox Studio MCP: https://create.roblox.com/docs/studio/mcp
- Habilidades nativas documentadas: https://github.com/Roblox/creator-docs/blob/main/content/en-us/assistant/skills.md

## Diagnóstico e medição

- Otimização geral: https://create.roblox.com/docs/performance-optimization
- Identificação de gargalos: https://create.roblox.com/docs/performance-optimization/identify
- Redução de custo por subsistema: https://create.roblox.com/docs/performance-optimization/improve
- Script Profiler: https://create.roblox.com/docs/studio/optimization/scriptprofiler
- MicroProfiler: https://create.roblox.com/docs/performance-optimization/microprofiler
- LibMP (orientações do projeto oficial): https://github.com/Roblox/libmp/blob/main/docs/SKILL.md
- Scene Analysis: https://create.roblox.com/docs/performance-optimization/scene-analysis
- Network simulation: https://create.roblox.com/docs/studio/network-simulator

## Técnicas e APIs oficiais

| Domínio | Documentação principal |
|---|---|
| Luau: tabelas, allocator, GC, fast paths | https://luau.org/performance/ |
| Luau: tipos / `--!strict` | https://luau.org/typecheck/ |
| `--!optimize` e directives | https://create.roblox.com/docs/luau/comments |
| Native codegen / `@native` | https://create.roblox.com/docs/luau/native-code-gen · https://luau.org/attributes/ |
| Parallel Luau, Actors, thread safety | https://create.roblox.com/docs/scripting/multithreading · https://create.roblox.com/docs/reference/engine/classes/Actor |
| `task` e scheduler | https://create.roblox.com/docs/reference/engine/libraries/task |
| RemoteEvent / UnreliableRemoteEvent | https://create.roblox.com/docs/scripting/events/remote |
| Buffers binários | https://create.roblox.com/docs/reference/engine/libraries/buffer |
| Rede e network ownership | https://create.roblox.com/docs/physics/network-ownership |
| Física e constraints | https://create.roblox.com/docs/physics |
| Raycasting, overlaps, filtros | https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams · https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams |
| Streaming e consultas locais | https://create.roblox.com/docs/workspace/streaming · https://create.roblox.com/docs/workspace/streaming/techniques |
| GPU/visuais/QualityLevel | https://create.roblox.com/docs/performance-optimization/improve · https://create.roblox.com/docs/reference/engine/enums/QualityLevel |

## Referências externas comparadas (sem copiar nem depender)

- Luau isolado de engine: https://github.com/luumenlabs/luau-skills/blob/main/skills/luau/luau-performance/SKILL.md
- Benchmark puro vs API Roblox: https://github.com/Do-Big-Studios/agent-skills/blob/master/optimize-luau/SKILL.md
- Uso da habilidade nativa de profiling: https://github.com/emiliancristea/roblox-dev-skills/blob/main/.agents/skills/roblox-performance-profiling/SKILL.md
- Exemplo amplo de perf: https://github.com/EL4CTEO/roblox-skills/blob/main/skills/roblox-performance/SKILL.md

**Limites de conhecimento:** algumas técnicas (dirty sets, coalescing, índices espaciais, SoA, idempotência) são padrões gerais de engenharia, não APIs com promessa de ganho pela Roblox. Suas condições de eficácia dependem do sistema concreto. `rbx-luau-heap-profiling` não foi confirmada como habilidade oficial, mesmo que ferramentas de profiling de memória existam. Números de limites e nomes de APIs podem mudar.

## Instalação do Codex Desktop — contexto herdado da v1.6.1

- OpenAI, *Build skills*, diretórios de skills locais e detecção: https://learn.chatgpt.com/docs/build-skills
- OpenAI, *skill-installer* e local `$CODEX_HOME/skills`: https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md
- Evidência fornecida neste projeto: capturas do Windows Explorer com `C:\Users\gubertaglia\.codex\skills` contendo Caveman/Ponytail, seguidas da lista `Roblox Systems Audit`, `Roblox Root Cause` e `Roblox Optimize` marcada como **Arquivo local**. **A instalação local, e não o profiling/integração, foi confirmada.**


## Fontes específicas e critérios da v1.8

- Roblox, fases e scheduler: https://create.roblox.com/docs/performance-optimization/microprofiler/task-scheduler
- Roblox, eventos Deferred: https://create.roblox.com/docs/scripting/events/deferred
- Roblox, Server Authority, prediction e rollback: https://create.roblox.com/docs/projects/server-authority
- Roblox, character e SLIM: https://create.roblox.com/docs/characters
- Roblox, streaming e modos de modelo: https://create.roblox.com/docs/workspace/streaming
- Roblox, UI/ScreenGui: https://create.roblox.com/docs/reference/engine/classes/ScreenGui
- Roblox, performance/tags UI: https://create.roblox.com/docs/performance-optimization/microprofiler/tag-table
- Roblox, persistência DataStore: https://create.roblox.com/docs/cloud-services/data-stores/best-practices
- Roblox, MemoryStore: https://create.roblox.com/docs/cloud-services/memory-stores/best-practices
- Luau, sistema de tipos: https://luau.org/types/ e https://luau.org/types/type-refinements/
- Roblox, habilidades integradas e limites de nome do Roblox Assistant (distinto das skills locais do Codex): https://github.com/Roblox/creator-docs/blob/main/content/en-us/assistant/skills.md
- Roblox, LibMP e skill oficial: https://github.com/Roblox/libmp/blob/main/docs/SKILL.md
- Roblox, RDC 2025, *Top Game Performance Tales*: https://www.youtube.com/watch?v=rwLEnBtXr30
- Transcrição **terceirizada**, não fonte primária dos detalhes dos dois estudos: https://prepublish.ai/youtube-transcript/rwLEnBtXr30
- Desenvolvedor, changelog público de Dead Serious: https://devforum.roblox.com/t/dead-serious-update-log/4999072

**Critério da v1.8:** referências locais para mecanismos e escolhas que tendem a permanecer válidos; consulta à documentação oficial para assinaturas, limites, thread-safety, recursos em rollout e APIs recentes. Casos públicos são analogias, não acesso ao código interno dos jogos. O 'decision kernel' é heurística criada para a skill, não uma equação disponibilizada pela engine.

## Fontes oficiais específicas da v1.9

- Model e enums: https://create.roblox.com/docs/reference/engine/classes/Model · https://create.roblox.com/docs/reference/engine/enums/ModelLevelOfDetail · https://create.roblox.com/docs/reference/engine/enums/ModelStreamingMode
- Streaming: https://create.roblox.com/docs/workspace/streaming
- BasePart, massa, colisão, toque, consulta: https://create.roblox.com/docs/reference/engine/classes/BasePart · https://create.roblox.com/docs/physics/assemblies
- Raycasts: https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams
- Mesh/Union: https://create.roblox.com/docs/reference/engine/classes/MeshPart · https://create.roblox.com/docs/reference/engine/classes/TriangleMeshPart · https://create.roblox.com/docs/reference/engine/classes/PartOperation
- CollisionFidelity e FluidFidelity: https://create.roblox.com/docs/reference/engine/enums/CollisionFidelity · https://create.roblox.com/docs/reference/engine/enums/FluidFidelity
- Motor6D/WeldConstraint: https://create.roblox.com/docs/reference/engine/classes/Motor6D · https://create.roblox.com/docs/reference/engine/classes/WeldConstraint

Estas fontes sustentam semântica e API, **não** ganhos medidos de desempenho. Verificar alterações futuras na engine.

## Fontes verificadas para correções v1.9.1

- `ModelLevelOfDetail.Automatic` atualmente equivalente a `Disabled`: https://create.roblox.com/docs/reference/engine/enums/ModelLevelOfDetail.md
- `TriangleMeshPart.FluidFidelity` para forças e torques aerodinâmicos, dependentes de `Workspace.FluidForces` e configuração com permissões adequadas: https://create.roblox.com/docs/reference/engine/classes/TriangleMeshPart.md
- `Motor6D` substituído por `AnimationConstraint` para avatares atualizados; `AvatarJointUpgrade` em personagens R15: https://create.roblox.com/docs/reference/engine/classes/Motor6D.md
- `AnimationConstraint`: https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint.md

Fontes oficiais sustentam a semântica da API, **não** ganhos medidos de CPU, GPU, FPS ou RAM.

## Referências para procedimentos v1.10.0

- Roblox, fronteira de confiança cliente/servidor e validação: https://create.roblox.com/docs/scripting/security/client-server-boundary
- Roblox, RemoteEvent/UnreliableRemoteEvent/RemoteFunction: https://create.roblox.com/docs/scripting/events/remote
- Roblox, `RemoteFunction` e semântica de chamada: https://create.roblox.com/docs/reference/engine/classes/RemoteFunction
- Roblox, inspeção de custos de rede (sem equivaler atribuição a pacote): https://create.roblox.com/docs/performance-optimization/microprofiler/network
- Roblox, streaming e presence: https://create.roblox.com/docs/workspace/streaming
- Roblox, network ownership: https://create.roblox.com/docs/physics/network-ownership

**Nota de método:** "static-first" e orçamento flexível de ferramentas são **decisões de design destas skills**, não um protocolo oficial imposto pela Roblox. O custo de cota relatado em um caso de usuário não equivale a benchmark controlado de economia de tokens. Nenhuma fonte aqui comprova ganhos quantitativos para a v1.10.0.

## Fontes para controle de execução v2.0.0

- OpenAI, adaptação de skills e prompts a modelos agentes, progressive disclosure e conclusão: https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
- OpenAI, documentação de skills: https://developers.openai.com/codex/skills

As regras de checkpoint, reutilização de evidências e agrupamento seguro são decisões de design deste pacote inspiradas nessas orientações; não são garantia de redução de cota nem mecanismo de cobrança. As APIs e referências Roblox anteriores foram preservadas; esta revisão não é uma revalidação integral das APIs do engine.

## Motivação da v2.1.0

A política de responsabilidade pela validação decorre de observações de uso relatadas pelo mantenedor e da preferência explícita por realizar testes práticos pessoalmente. Não constitui nova afirmação sobre a API Roblox, regras de cota ou causalidade de consumo. As fontes técnicas existentes continuam aplicáveis; não houve pesquisa externa adicional nesta atualização.

## Motivação da v2.2.0

Refinamentos operacionais derivados das adaptações manuais de prompts e preferências do mantenedor, não de nova pesquisa de APIs. As fontes técnicas anteriores continuam aplicáveis; nenhum teste comportamental ou ganho de cota foi demonstrado nesta atualização.

## Motivação da v2.3.0

Planejamento estratégico e compromissos de qualidade derivam do pedido do mantenedor e das referências técnicas já presentes, especialmente [núcleo de decisão](roblox-core/references/optimization/decision-kernel.md), [render e VFX](roblox-core/references/optimization/rendering-and-vfx.md) e [planejamento e trade-offs](roblox-core/references/optimization/performance-planning-and-tradeoffs.md). São critérios de engenharia, não novas APIs nem garantias oficiais. Nenhuma pesquisa externa ou medição de jogo foi realizada nesta atualização.

## Motivação da v2.4.0

Avaliação do valor funcional, julgamento independente e limites consultivos decorrem das solicitações do mantenedor e do prompt de análise/diagnóstico/plano fornecido, combinados com as referências existentes de [planejamento e trade-offs](roblox-core/references/optimization/performance-planning-and-tradeoffs.md) e [contratos e arquitetura](roblox-core/references/architecture/contracts-state-and-architecture.md). São heurísticas de engenharia, não novos fatos sobre APIs Roblox. Não houve pesquisa externa, teste comportamental ou medição de desempenho nesta atualização.

## Fontes específicas da v2.5.0

- Roblox Creator Hub, [Script Sync](https://create.roblox.com/docs/pt-br/scripting/sync), para mapeamento, sufixos, propagação de operações e resolução de conflitos.
- Roblox Creator Hub, [fluxos baseados em arquivos](https://create.roblox.com/docs/projects/file-based-workflows), para distinguir Script Sync de Rojo e outros fluxos.

## Escopo da v2.6.0

Níveis e autorização são convenções de fluxo definidas pelo mantenedor e refinadas nesta versão, não funcionalidades nativas do Codex ou Roblox. Nenhuma nova API ou afirmação de comportamento da engine foi introduzida. Fontes anteriores preservadas; eficácia comportamental e economia de cota ainda não verificadas.
