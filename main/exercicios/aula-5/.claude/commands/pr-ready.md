---
name: pr-ready
description: Executa checklist pré-PR: lint, testes, segurança e revisão de CLAUDE.md antes de abrir o PR.
---

# /pr-ready

## O que faz

<!-- TODO: stub — o aluno preenche este arquivo durante a Aula 5 -->

Executa a sequência de verificações necessárias antes de abrir um PR:
lint, testes, checklist de segurança e verificação de CLAUDE.md.

## Passos de execução

1. <!-- Rodar lint/format via PostToolUse hook -->
2. <!-- Rodar suite de testes -->
3. <!-- Verificar que CLAUDE.md tem ≤ 150 linhas -->
4. <!-- Acionar security-reviewer no diff -->
5. <!-- Gerar sumário de prontidão -->

## Inputs esperados

- `$ARGUMENTS`: (opcional) caminho do diff ou branch

## Outputs produzidos

- Saída inline com status de cada verificação
- Sinalização de HITL se algum achado for high/critical

## Gate de HITL

- Achados `critical` ou `high` do security-reviewer bloqueiam o PR até revisão humana.
