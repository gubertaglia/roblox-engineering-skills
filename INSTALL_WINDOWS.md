# Instalação — Roblox Core v3.0.0 (Codex Desktop / Windows)

1. Baixe o ZIP da [release](https://github.com/gubertaglia/roblox-engineering-skills/releases) e extraia.
2. Identifique o diretório de skills efetivamente reconhecido pelo Codex. Em instalações existentes deste projeto foi usado `%USERPROFILE%\.codex\skills`; instalações que seguem o diretório pessoal de Agent Skills podem usar `%USERPROFILE%\.agents\skills`. Use o caminho verificado em Personalizar/Habilidades, não ambos.
3. Copie somente a pasta completa `roblox-core`, contendo `SKILL.md`, `agents/openai.yaml` e `references/`, para o diretório ativo. Se usar a interface de instalação de skills, selecione o pacote/pasta equivalente.
4. Atualize a página de habilidades, abra uma tarefa nova e confirme a descoberta de **Roblox Core** pelo seletor `$roblox-core`. A descoberta não comprova acesso ao Studio.
5. Confira uma tarefa estática simples antes de desativar as skills antigas conforme [MIGRATION.md](MIGRATION.md).

Não copie a pasta externa da distribuição como uma skill. Não duplique entre diretórios. Não instale Ponytail, Plan, Caveman, Studio MCP ou CLI por obrigação; o núcleo não depende deles.

Se o Studio estiver conectado, identifique sessão, place e modo; a skill não concede permissões e não inicia Play por padrão. Sem MCP, ainda permite planejamento, análise de Source e revisão. Para conferir a estrutura distribuída, execute `python3 tools/validate_package.py` na raiz, se houver Python.
