# Exercício — Aula 1: Code review, smells e qualidade de código com IA

> Referência: Módulo 3 IH-261, CESAR 2026.1 — "Code review, smells e qualidade de código com IA"

---

## Objetivo

Quero construir um workflow de code review multiagente que identifique code smells em uma
codebase real e consolide os achados em um relatório com gate de severidade — sem precisar
revisar manualmente cada arquivo.

---

## Contexto

O arquivo `sample_code.py` nesta pasta contém código Python funcional com algumas escolhas
de design questionáveis. Sua tarefa é criar um slash command `/review` que orquestre pelo
menos três subagents especializados em paralelo (`code-reviewer`, `smell-detector`,
`maint-reviewer`), consolidar os achados e aplicar um gate de severidade: achados
`high`/`critical` ficam sinalizados para revisão humana (HITL); os demais são listados sem
bloquear o fluxo.

Não modifique `sample_code.py` antes de rodar o review. O objetivo desta aula é detectar
problemas; a correção vem depois.

---

## Critério de conclusão

A suite de testes que valida sua solução está em:

```
main/testes/test-bug-001-003-aula1-smells.py
```

Execute de dentro de `out/IH-261/repo-alunos/`:

```bash
python -m pytest main/testes/test-bug-001-003-aula1-smells.py -v
```

Todos os testes devem passar. Os testes verificam a interface da API do módulo após suas
correções — se algum falhar, a mensagem de erro indica o que ainda está errado.

Adicionalmente, ao final do exercício você deve ter:

- `.claude/commands/review.md` — slash command `/review` funcional com 3+ subagents em paralelo
- `review-report.md` — relatório consolidado com achados classificados por severidade e gate de HITL aplicado

---

## Dica de abordagem

Comece pelo tópico da aula sobre "subagents especializados e fan-out": cada subagent recebe
uma categoria de smell diferente (Long Method, Código Morto, Duplicação) e os resultados
são agregados pelo orquestrador antes de aplicar o gate de severidade.

---

## Desafio pós-aula

Estenda o comando `/review` para revisar apenas o diff de um PR (`git diff main`) em vez
do arquivo completo. Ajuste o `review-report.md` para mostrar apenas achados em linhas
alteradas — revisão evolutiva, não revisão do arquivo inteiro.
