# CLAUDE.md — IH-261 Módulo 3

## O que é este projeto

Repositório de exercícios do Módulo 3 do curso "IA para Devs" (IH-261, CESAR 2026.1).
Tema: Qualidade, Segurança e Autonomia com Claude Code.

## Ferramenta base

- **Claude Code 2.1** (`claude --version` deve retornar `2.1.x`)
- Version floor: 2.1 — recursos usados nos exercícios (hooks, subagents, skills, plugins) requerem esta versão mínima.

## Estrutura de pastas

```
exercicios/
  aula-1/   — code review multiagente, slash command /review
  aula-2/   — security-reviewer, hook PreToolUse de secrets
  aula-3/   — system-mapper, workflow /debug, testes de caracterização
  aula-4/   — refatoração segura, benchmarks antes/depois
  aula-5/   — CLAUDE.md curado, AGENTS.md, hooks, slash commands
  aula-6/   — plugin instalável do time, MCP server, calculadora de custo
```

## Como buildar e testar

Para rodar os testes de caracterização de cada aula (a partir da raiz `repo-alunos/`):

```bash
# Todos os bugs de uma vez:
python -m pytest main/testes/ -v

# Por aula:
python -m pytest main/testes/test-bug-001-003-aula1-smells.py -v      # Aula 1 — code smells
python -m pytest main/testes/test-bug-004-006-aula2-security.py -v    # Aula 2 — segurança
python -m pytest main/testes/test-bug-007-aula3-order-processor.py -v # Aula 3 — debugging
python -m pytest main/testes/test-bug-008-009-aula4-refactor.py -v    # Aula 4 — refatoração
python -m pytest main/testes/test-bug-010-aula5-claude-md.py -v       # Aula 5 — CLAUDE.md
```

Os testes falham na árvore `main/` (versão com bugs) e passam contra o gabarito:

```bash
# Rodar contra o gabarito (deve PASSAR):
GABARITO=1 python -m pytest main/testes/<test-file>.py -v
```

Consulte o `README.md` de cada `exercicios/aula-<n>/` para o enunciado completo e a checklist de entrega.

Padrão geral de interação com Claude Code:
```bash
# Dentro de exercicios/aula-<n>/
claude "<instrução do exercício>"
```

## Convenções

- Branch de trabalho: `aluno/<seu-nome>`.
- Um PR por aula com os artefatos da checklist do `exercicios/aula-<n>/README.md`.
- HITL é obrigatório para achados `critical` e `high` — não automatize o julgamento de segurança.
- PreToolUse com exit 2 é enforcement; regras em CLAUDE.md são sugestão.

## Limites de escopo

- Não modifique arquivos fora de `exercicios/` sem instrução explícita do enunciado.
- Não commite secrets reais — o hook PreToolUse da Aula 2 bloqueia padrões conhecidos.
- CLAUDE.md do projeto (este arquivo) deve ter ≤ 150 linhas. Detalhe vai em `agent_docs/`.
