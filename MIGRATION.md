# Migração — Roblox Core v3.0.0

Esta versão consolida rbx-audit, rbx-root-cause, rbx-optimize, rbx-review (opcional) e roblox-ui-engineering em uma só skill pública, `$roblox-core`. As referências são reorganizadas e a autorização de testes N0–N4 continua vinculante. Veja [mapa das referências](MIGRATION_MAP.md).

1. Preserve uma cópia das versões anteriores, fora dos diretórios ativos de skills.
2. Instale a pasta completa `roblox-core` conforme [INSTALL_WINDOWS.md](INSTALL_WINDOWS.md).
3. Confirme descoberta e uma tarefa representativa em modo estático. Quando estiver satisfeito, desative ou mova as cinco skills anteriores para fora da pasta ativa. Não deixe coexistirem sem necessidade; não altere outras skills.
4. Nos prompts e preferências de projeto, troque os nomes antigos por `$roblox-core` e mantenha a intenção explícita (diagnóstico, auditoria, plano, otimização, implementação, revisão ou UI). Preserve restrições de autorização existentes, inclusive só solicitar testes indispensáveis.
5. Se precisar voltar, desative a nova skill e restaure as anteriores. A [v2.6.0 de engenharia](https://github.com/gubertaglia/roblox-engineering-skills/releases/tag/v2.6.0) permanece disponível. O repositório independente de UI não está mais acessível no endereço original; restaurar a skill de UI separadamente requer uma cópia salva anteriormente. As referências de UI migradas estão em [roblox-core/references/ui/](roblox-core/references/ui/).

Não há instalação automática no Codex nem execução/testes no Roblox Studio por publicar esta release. Não foi comprovada economia de tokens ou equivalência comportamental. Revise as avaliações propostas antes de usar em decisões de alto risco.
