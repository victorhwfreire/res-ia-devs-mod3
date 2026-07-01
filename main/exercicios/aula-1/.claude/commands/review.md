---
name: review
description: Dispara um enxame de subagents especializados para code review paralelo e consolida os achados com gate de severidade.
---

# /review

## O que faz

Executa 3+ subagents especializados em paralelo (code-reviewer, smell-detector, maint-reviewer),
consolida os achados e gera `review-report.md` com gate de severidade (HITL para high/critical).

## Passos de execução

1. **Fan-out** — ler o alvo (`$ARGUMENTS`) e invocar os 3 subagents numa única mensagem
   (chamadas de tool paralelas). Cada um é definido em `.claude/agents/` (`code-reviewer`,
   `smell-detector`, `maint-reviewer`) com um foco distinto e a mesma instrução de saída
   (achado = Título, Local `arquivo:linha`, Severidade `low|medium|high|critical`, Descrição, Sugestão):
   - `code-reviewer` → correção: erros de lógica, edge cases, branches mortos, exceções não tratadas.
   - `smell-detector` → code smells: Long Method / lista de parâmetros longa, Código Morto (`if False`,
     comentado, `elif` no-op), Duplicação, números mágicos, anti-pattern `== True`.
   - `maint-reviewer` → manutenibilidade: acoplamento, coesão, complexidade ciclomática, nomes,
     separação de responsabilidades (validação que deveria ser função à parte).
2. **Consolidar** — aguardar os 3 outputs; deduplicar por local/tema; para achados repetidos,
   adotar a **maior** severidade entre os agentes e registrar quais agentes o reportaram.
   Se algum subagent falhar (ex.: limite de sessão), reexecutá-lo antes de consolidar.
3. **Gate + relatório** — ordenar por severidade e gravar `review-report.md`: tabela-resumo,
   seções por severidade, e o gate HITL (ver abaixo). Não modificar o código-alvo — esta fase é
   de detecção; a correção é um passo humano posterior.

## Inputs esperados

- `$ARGUMENTS`: caminho do arquivo ou diff a ser revisado

## Outputs produzidos

- `review-report.md` — relatório consolidado com achados classificados por severidade

## Gate de HITL

- Achados `low` e `medium`: adicionados ao relatório automaticamente.
- Achados `high` e `critical`: sinalizam para revisão humana antes de prosseguir.
