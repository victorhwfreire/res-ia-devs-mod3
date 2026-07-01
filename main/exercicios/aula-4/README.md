# Exercício — Aula 4: Refatoração segura, eficiência e performance com IA

> Referência: Módulo 3 IH-261, CESAR 2026.1 — "Refatoração segura, eficiência e performance com IA"

---

## Objetivo

Quero refatorar um módulo legado de forma segura — com testes de caracterização como
guardrail — e comprovar ganhos de performance com benchmarks antes/depois, sem alterar
o comportamento observável do sistema.

---

## Contexto

O arquivo `legacy_module.py` nesta pasta implementa funcionalidades de geração de relatórios
e filtragem de transações que apresentam problemas de design e performance identificados
em produção: o tempo de execução cresce de forma não-linear conforme o volume de dados
aumenta, e uma refatoração anterior introduziu silenciosamente um comportamento incorreto
no tratamento de erros.

Sua tarefa tem quatro etapas:

**Etapa 1 — Testes de caracterização**
Antes de qualquer mudança, escreva testes que documentam o comportamento atual de
`legacy_module.py`. Esses testes são o seu guardrail: se quebrarem durante a refatoração,
você saberá que alterou um comportamento.

**Etapa 2 — Análise de performance**
Use um subagent de análise de performance para identificar gargalos algorítmicos no módulo.
Meça o tempo de execução das funções principais antes da refatoração (use `timeit` ou
`cProfile`) e documente a complexidade algorítmica identificada.

**Etapa 3 — Refatoração incremental**
Refatore `legacy_module.py` em pequenos passos, verificando que os testes de caracterização
continuam passando após cada passo. Um commit por passo de refatoração.

**Etapa 4 — `perf-report.md`**
Documente o antes e o depois: complexidade algorítmica identificada, benchmark de tempo
antes/depois com premissas explícitas (tamanho de dataset, número de execuções), e achados
do subagent de performance.

---

## Critério de conclusão

A suite de testes que valida sua solução está em:

```
main/testes/test-bug-008-009-aula4-refactor.py
```

Execute de dentro de `out/IH-261/repo-alunos/`:

```bash
python -m pytest main/testes/test-bug-008-009-aula4-refactor.py -v
```

Todos os testes devem passar. Os testes verificam tanto a estrutura algorítmica do módulo
refatorado (complexidade) quanto o comportamento de propagação de erros — se um erro estava
sendo silenciado antes, ele deve ser visível ao chamador após a refatoração.

---

## Dica de abordagem

Consulte o tópico da aula sobre "anti-padrão: refatorar mudando comportamento sem rede de
testes": qualquer mudança que faça um teste de caracterização falhar é uma mudança de
comportamento que precisa de HITL antes de prosseguir — não automatize esse julgamento.

---

## Desafio pós-aula

Adicione ao `perf-report.md` uma seção "Limites da análise": descreva um cenário onde a
melhoria algorítmica documentada *não* resultaria em ganho observável em produção (ex.:
dataset pequeno, overhead de I/O dominante). Isso exercita o pensamento crítico sobre
quando otimizar e quando parar.
