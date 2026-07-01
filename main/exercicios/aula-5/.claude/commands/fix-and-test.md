---
name: fix-and-test
description: Aplica uma correção apontada por um achado de revisão e roda os testes para confirmar que nada foi quebrado.
---

# /fix-and-test

## O que faz

<!-- TODO: stub — o aluno preenche este arquivo durante a Aula 5 -->

Recebe um achado de revisão (localização + descrição), aplica a correção e executa
a suite de testes completa para confirmar testes verdes.

## Passos de execução

1. <!-- Ler o achado de $ARGUMENTS (arquivo + linha + descrição) -->
2. <!-- Propor e aplicar a correção (HITL se a mudança de comportamento for detectada) -->
3. <!-- Rodar suite de testes -->
4. <!-- Reportar resultado: verde / vermelho + evidência -->

## Inputs esperados

- `$ARGUMENTS`: descrição do achado — ex.: "security-checklist.md linha 12: SQL injection em get_user()"

## Outputs produzidos

- Saída inline com a correção aplicada e resultado dos testes
- HITL acionado se testes de caracterização quebrarem após a correção

## Gate de HITL

- Se qualquer teste de caracterização falhar após a correção, pause e acione revisão humana.
