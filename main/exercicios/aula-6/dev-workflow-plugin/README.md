# dev-workflow-plugin

> Scaffold do plugin instalável do time — Aula 6 do Módulo 3 (IH-261).
> O aluno preenche este diretório durante o hands-on da Aula 6, empacotando
> os artefatos construídos nas Aulas 1–5.

## Instalação

<!-- TODO: o aluno preenche as instruções de instalação -->

```bash
# Exemplo (preencher com o comando real após construir o plugin):
# cp -r dev-workflow-plugin ~/.claude/plugins/
```

## O que este plugin contém

<!-- TODO: o aluno documenta o conteúdo após construir -->

| Componente | Aula de origem | Status |
|---|---|---|
| `/review` (slash command) | Aula 1 | [ ] incluído |
| `security-reviewer` (subagent) | Aula 2 | [ ] incluído |
| Hook `check-secrets.sh` (PreToolUse) | Aula 2 | [ ] incluído |
| `system-mapper` (subagent) | Aula 3 | [ ] incluído |
| `performance-reviewer` (subagent) | Aula 4 | [ ] incluído |
| `/pr-ready` (slash command) | Aula 5 | [ ] incluído |
| `/fix-and-test` (slash command) | Aula 5 | [ ] incluído |
| Hook `format-on-save.sh` (PostToolUse) | Aula 5 | [ ] incluído |
| MCP server configurado | Aula 6 | [ ] incluído |

## Estrutura de diretórios

```
dev-workflow-plugin/
├── README.md                    # este arquivo
├── plugin.json                  # manifesto do plugin
├── .claude/
│   ├── commands/                # slash commands das aulas 1, 5
│   ├── skills/                  # skills das aulas 5, 6
│   └── subagents/               # subagents das aulas 1–4
├── hooks/                       # hooks PreToolUse e PostToolUse
├── mcp/                         # configuração do MCP server
├── settings.json                # hooks registrados
├── CLAUDE.md                    # instrução persistente do plugin
├── AGENTS.md                    # instrução interoperável
├── cost-calculator.md           # estimativa de custo (Aula 6)
└── security-surface.md          # avaliação de superfície de ataque (Aula 6)
```
