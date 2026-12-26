# Roblox Core — Roblox Engineering Skills v3.0.0

Uma skill modular para engenharia especializada em Roblox Studio e Luau: planejar, implementar, corrigir, diagnosticar, otimizar, auditar, revisar e criar/refinar UI. A v3.0.0 unifica rbx-audit, rbx-root-cause, rbx-optimize, rbx-review e Roblox UI Engineering v1.4.0 ([referências de UI incorporadas](roblox-core/references/ui/)) em **`$roblox-core`**.

## Instalação
Baixe a distribuição em [Releases](https://github.com/gubertaglia/roblox-engineering-skills/releases). Copie a pasta completa `roblox-core` para o diretório de skills reconhecido pelo seu Codex. Consulte [instalação Windows](INSTALL_WINDOWS.md) e [migração](MIGRATION.md). Não instale a raiz do repositório como skill.

## Uso
| Intenção | Exemplo |
|---|---|
| Desenvolver | `$roblox-core` Implemente o sistema respeitando a arquitetura existente. |
| Planejar | `$roblox-core $plan` Planeje uma melhoria; não altere o jogo. |
| Diagnosticar | `$roblox-core` Investigue o sintoma e indique a menor correção. |
| Otimizar | `$roblox-core` Analise o custo de replicação e proponha alternativas. |
| Auditar | `$roblox-core` Audite contratos e riscos do sistema, somente leitura. |
| Revisar | `$roblox-core` Revise o diff e identifique regressões. |
| UI | `$roblox-core` Crie um HUD adaptativo à identidade do jogo. |

As combinações abaixo são opcionais; use os nomes reconhecidos pelo seletor de skills:
- Desenvolvimento: `$caveman $ponytail $roblox-core`
- Planejamento: `$caveman $ponytail $roblox-core $plan`
- Auditoria: `$caveman $ponytail-audit $roblox-core`
- Revisão: `$caveman $ponytail-review $roblox-core`

Ponytail favorece simplicidade, Plan planejamento, Caveman concisão, e Roblox Core engenharia de domínio. Não são dependências. Não duplique investigações e não confunda concisão com omissão de risco.

## Como funciona
- [SKILL.md](roblox-core/SKILL.md): núcleo único, seleção por intenção, autorização, integração e entrega.
- `references/`: conhecimento sob demanda sobre arquitetura, diagnóstico, desempenho, implementação, segurança, revisão, UI e Studio.
- [Mapa de migração](MIGRATION_MAP.md): correspondência das 38 referências anteriores, mais nova orientação de implementação.
- [Fontes](SOURCES.md): documentação oficial e contexto técnico.

## Controle de execução
Análise estática primeiro; Source e evidências existentes, referências pertinentes e parada por suficiência. Permissões explícitas prevalecem. Acesso ao MCP não permite publicar ou iniciar testes por conta própria.

| Validação | Escopo qualitativo |
|---|---|
| N0 | análise estática e Edit não destrutivo |
| N1 | unitário/reprodução pontual |
| N2 | Play dirigido/profiling focal |
| N3 | benchmark, multi-cliente, estresse ou instrumentação relevante |
| N4 | campanha extensa |

Sem autorização runtime clara, o usuário realiza os testes práticos. Uma solicitação de teste de valor material informa nível, necessidade, escopo, custo, parada e alternativa. Não execute N1–N4 sem autorização.

Em projeto Script Sync, use arquivos ativos para código sincronizado e MCP em Edit para instâncias/propriedades e scripts fora do sync. Edite cada alvo por um caminho. Preserve divergências até esclarecer qual versão está ativa.

Preferência opcional para AGENTS.md do projeto:
> Eu realizo os testes no Roblox Studio, avaliações visuais e medições. Não inicie Play/Stop, simulação, instrumentação, profiling, benchmarks ou multi-cliente sem autorização específica. Pode solicitar autorização de teste com valor decisório material, salvo restrição mais específica. Use as raízes ativas do Script Sync e um único caminho de edição por alvo. Não publique nem salve o place sem autorização.

## Verificação e limites
Execute `python3 tools/validate_package.py` na raiz para verificar metadados, links, mapeamento e manifesto. A CI gera e verifica o ZIP. As avaliações em [EVALUATION_CASES.md](EVALUATION_CASES.md) e [INTEGRATION_TESTS.md](INTEGRATION_TESTS.md) são protocolos, não resultados de Codex/Studio. A unificação estrutural não comprova ganhos de FPS, qualidade de agente ou economia de tokens/cota. Studio MCP é opcional e suas capacidades precisam ser descobertas na sessão.
