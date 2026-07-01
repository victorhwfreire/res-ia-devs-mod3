# security-surface.md — Avaliação de superfície de ataque do Dev Workflow Plugin

> O aluno preenche durante a Aula 6. Requisito mínimo: 2 riscos identificados com gates de HITL.

## Inventário de componentes com capacidade de escrita ou acesso externo

| Componente | Tipo | Capacidade de escrita? | Acesso externo? |
|---|---|---|---|
| MCP filesystem | MCP server | Sim | Não |
| MCP GitHub | MCP server | Sim | Sim |
| `check-secrets.sh` | Hook PreToolUse | Não | Não |
| `format-on-save.sh` | Hook PostToolUse | Sim (formata arquivo) | Não |

## Riscos identificados

### Risco 1: <!-- nome do risco -->

- **Componente:** <!-- preencher -->
- **Tipo de ameaça:** <!-- ex.: tool poisoning, prompt injection, rug pull -->
- **Cenário de ataque:** <!-- descreva em 2–3 frases -->
- **Gate de HITL configurado:** <!-- sim/não + como -->
- **Mitigação adicional:** <!-- preencher -->

### Risco 2: <!-- nome do risco -->

- **Componente:** <!-- preencher -->
- **Tipo de ameaça:** <!-- preencher -->
- **Cenário de ataque:** <!-- preencher -->
- **Gate de HITL configurado:** <!-- preencher -->
- **Mitigação adicional:** <!-- preencher -->

## Operações que requerem confirmação humana (HITL)

| Operação | Motivo |
|---|---|
| MCP com capacidade de escrita (filesystem, GitHub) | Risco de modificação involuntária de arquivos fora do escopo |
| Qualquer skill que injeta no system prompt | Risco de prompt injection via SKILL.md comprometido |
| <!-- adicionar --> | <!-- preencher --> |

## Operações automatizadas (sem HITL)

| Operação | Justificativa |
|---|---|
| Leitura de arquivos locais | Somente leitura, sem efeito colateral |
| Achados low/medium do security-reviewer | Triagem automatizada conforme gate de severidade da Aula 1 |
| Formatação via PostToolUse | Operação reversível (git diff / revert) |
