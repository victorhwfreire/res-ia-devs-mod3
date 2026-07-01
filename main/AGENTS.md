# AGENTS.md — IH-261 Módulo 3

Standard interoperável (Linux Foundation 2026) para ferramentas de agente.
Suportado por Claude Code, Cursor, Continue.dev, Aider e OpenHands.

## Projeto

IH-261 — IA para Devs, Módulo 3: Qualidade, Segurança e Autonomia com Claude Code (CESAR 2026.1).

## Ferramenta primária

Claude Code 2.1 (`claude --version >= 2.1.x`)

## Comandos essenciais

```bash
# Verificar instalação
claude --version

# Rodar Claude Code em modo interativo dentro de um exercício
cd exercicios/aula-<n>
claude

# Rodar um slash command (após configurado)
claude /review
claude /pr-ready
claude /fix-and-test
```

## Convenções do repositório

- Trabalhe dentro de `exercicios/aula-<n>/` — não modifique arquivos fora dessa árvore sem instrução explícita.
- Branch: `aluno/<seu-nome>`. Um PR por aula.
- Artefatos obrigatórios por aula estão listados no `exercicios/aula-<n>/README.md`.

## Limites de escopo do agente

- Leitura livre dentro do repositório.
- Escrita permitida dentro de `exercicios/`.
- Operações destrutivas (delete, overwrite fora de `exercicios/`) requerem confirmação humana (HITL).
- Nunca commitar secrets — o hook PreToolUse da Aula 2 bloqueia padrões conhecidos com exit 2.

## Referência rápida de conceitos

| Artefato | Onde mora | Aula |
|---|---|---|
| Slash commands | `.claude/commands/` | 1, 5 |
| Skills | `.claude/skills/` | 5, 6 |
| Subagents | `.claude/commands/` ou inline | 1, 2, 3, 4 |
| Hooks | `settings.json` | 2, 5 |
| Plugin instalável | `dev-workflow-plugin/` | 6 |
