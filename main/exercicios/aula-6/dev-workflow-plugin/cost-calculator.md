# cost-calculator.md — Estimativa de custo do Dev Workflow Plugin

> O aluno preenche com estimativas numéricas e premissas explícitas durante a Aula 6.

## Workflow analisado: `/review`

### Premissas

| Parâmetro | Valor |
|---|---|
| Número de subagents por execução | <!-- ex.: 3 --> |
| Tokens de input estimados por subagent | <!-- ex.: 5.000 --> |
| Tokens de output estimados por subagent | <!-- ex.: 1.000 --> |
| Modelo utilizado | <!-- ex.: Claude Sonnet 4.5 --> |
| Preço por milhão de tokens de input | <!-- ex.: $3,00 --> |
| Preço por milhão de tokens de output | <!-- ex.: $15,00 --> |
| Execuções por semana | <!-- ex.: 100 PRs --> |

### Cálculo por execução do `/review`

```
Tokens de input por execução  = <subagents> × <tokens input>  = ?
Tokens de output por execução = <subagents> × <tokens output> = ?

Custo por execução:
  Input:  (? / 1.000.000) × $? = $?
  Output: (? / 1.000.000) × $? = $?
  Total por execução: $?

Custo semanal (? execuções):
  $? × ? = $? / semana

Custo mensal estimado (4 semanas):
  $? / mês
```

### Comparação com outros workflows

| Workflow | Tokens/execução (est.) | Custo/execução (est.) | Execuções/semana |
|---|---|---|---|
| `/review` | | | |
| `/fix-and-test` | | | |
| `system-mapper` | | | |

### Observações e otimizações possíveis

<!-- Ex.: usar modelo mais barato para subagents de baixo risco,
     cachear outputs de subagents quando o diff não mudou, etc. -->
