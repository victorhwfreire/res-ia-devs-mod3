# Exercício — Aula 3: Sistemas legados: entendimento e debugging com IA

> Referência: Módulo 3 IH-261, CESAR 2026.1 — "Sistemas legados: entendimento e debugging com IA"

---

## Objetivo

Quero entender e diagnosticar um sistema legado desconhecido usando o agente como
investigador autônomo — sem modificar o código antes de ter um mapa do sistema e uma
hipótese de causa raiz documentada.

---

## Contexto

A pasta `legacy/` contém um módulo Python de processamento de pedidos (`order_processor.py`)
que apresenta comportamento incorreto em produção: clientes relatam que o valor cobrado não
corresponde ao pedido, e alguns pedidos inválidos passam pelo sistema sem serem rejeitados.

Sua tarefa tem três etapas, nesta ordem:

**Etapa 1 — Mapeamento (modo plan, sem edições)**
Use o subagent `system-mapper` para ler a codebase de `legacy/` e produzir `system-map.md`
com um diagrama Mermaid de pelo menos 5 componentes. Não edite nenhum arquivo de código
durante esta etapa.

**Etapa 2 — Testes de caracterização**
Antes de qualquer correção, escreva testes que fotografam o comportamento atual do sistema.
Esses testes devem passar no estado presente (buggy) — eles documentam o que o sistema
*faz*, não o que deveria fazer.

**Etapa 3 — Diagnóstico com `/debug`**
Execute o workflow `/debug` para reproduzir o comportamento incorreto, isolar a causa raiz
e produzir `root-cause.md`. O diagnóstico deve cobrir os dois sintomas relatados: cobrança
incorreta e pedidos sem itens aceitos pelo sistema.

`root-cause.md` deve conter: reprodução dos sintomas, hipótese de causa raiz para cada
sintoma, e evidência (trecho de código + comportamento observado) que suporta cada hipótese.
Trate o diagnóstico como um bug composto — os dois defeitos estão relacionados e se
manifestam de forma encadeada.

---

## Critério de conclusão

A suite de testes que valida sua solução está em:

```
main/testes/test-bug-007-aula3-order-processor.py
```

Execute de dentro de `out/IH-261/repo-alunos/`:

```bash
python -m pytest main/testes/test-bug-007-aula3-order-processor.py -v
```

Todos os testes devem passar após suas correções. Os testes verificam o cálculo de total
(incluindo todos os itens do pedido) e a rejeição correta de pedidos sem itens — sem que
o sistema levante exceção inesperada.

---

## Dica de abordagem

Use o tópico da aula sobre "modo plan (read-only) para investigação sem efeitos colaterais":
execute o mapeamento e o `/debug` sem permissão de escrita no código de produção. Só passe
para a correção depois que `root-cause.md` estiver completo e os testes de caracterização
estiverem escritos.

---

## Desafio pós-aula

Após corrigir os dois defeitos, adicione um teste de regressão ao conjunto de testes de
caracterização que garanta que ambos os comportamentos corretos permaneçam estáveis em
refatorações futuras. Documente em `root-cause.md` por que os dois defeitos se manifestam
de forma encadeada — e o que tornaria o sistema mais robusto a esse tipo de erro.
