# perf-report.md — Aula 4

> Template de relatório de performance. O aluno preenche após o ciclo de refatoração.

## Módulo refatorado

- **Arquivo:** <!-- preencher -->
- **Data:** <!-- preencher -->

## Análise de complexidade (antes)

| Métrica | Valor antes |
|---|---|
| Complexidade ciclomática | <!-- ex.: 18 --> |
| Linhas de código | <!-- ex.: 120 --> |
| Número de parâmetros da função principal | <!-- ex.: 8 --> |

## Gargalos identificados pelo subagent de performance

<!-- Liste os gargalos encontrados pelo subagent:
     - N+1 queries
     - Blocking operations
     - Complexidade algorítmica (O(n²), etc.)
     - Memory leaks
-->

## Benchmark antes da refatoração

```bash
# Comando de benchmark executado:
# <preencher>

# Resultado:
# <preencher — ex.: 450ms por execução, 120 queries por chamada>
```

## Análise de complexidade (depois)

| Métrica | Valor antes | Valor depois | Delta |
|---|---|---|---|
| Complexidade ciclomática | | | |
| Linhas de código | | | |
| Número de parâmetros da função principal | | | |

## Benchmark após a refatoração

```bash
# Comando de benchmark executado:
# <preencher — mesmo comando do benchmark anterior>

# Resultado:
# <preencher>
```

## Ganho documentado

<!-- Descreva o ganho em termos quantitativos.
     Ex.: "Redução de 450ms para 120ms (73% de melhora) — eliminação de N+1 queries." -->

## Histórico de commits (refatoração incremental)

<!-- Liste os commits em ordem, um por passo:
     1. <hash> — <descrição do passo>
     2. <hash> — <descrição do passo>
     ...
-->
