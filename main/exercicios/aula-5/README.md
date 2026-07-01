# Exercício — Aula 5: Instruções persistentes e workflows com Claude

> Referência: Módulo 3 IH-261, CESAR 2026.1 — "Instruções persistentes e workflows com Claude"

---

## Objetivo

Quero curar um `CLAUDE.md` que transmita o contexto essencial do projeto de forma enxuta,
usando progressive disclosure para detalhes — e encapsular os workflows recorrentes do
módulo em slash commands e hooks que funcionem sem intervenção manual.

---

## Contexto

O arquivo `CLAUDE.md` nesta pasta representa um cenário comum de projetos reais: um arquivo
que cresceu organicamente a cada incidente, acumulando regras redundantes, ADRs inline e
instruções conflitantes. Está funcional, mas prejudica a qualidade das sessões do agente.

Sua tarefa é curar esse arquivo até que ele seja enxuto, não-conflitante e use progressive
disclosure:

1. **Curar o `CLAUDE.md`**: reduza ao core essencial. Detalhes que não precisam estar
   no arquivo principal devem ser movidos para arquivos referenciados em `agent_docs/`
   (ex.: `agent_docs/coding-conventions.md`). O arquivo curado deve responder três
   perguntas: o que é o projeto, por que seus componentes existem, como buildar/testar.
2. **Escrever `AGENTS.md`**: comandos de build/test e convenções para interoperabilidade
   com outros agentes.
3. **Configurar dois hooks no `settings.json`**:
   - PostToolUse: formata/linta automaticamente após edições (ex.: `ruff format`).
   - PreToolUse: bloqueia operações destrutivas (ex.: `git push --force`).
4. **Criar dois slash commands**:
   - `.claude/commands/pr-ready.md`: executa lint, testes e gera um resumo do PR.
   - `.claude/commands/fix-and-test.md`: aplica uma correção pontual e roda os testes
     afetados, sem tocar no resto.

---

## Critério de conclusão

A suite de testes que valida sua solução está em:

```
main/testes/test-bug-010-aula5-claude-md.py
```

Execute de dentro de `out/IH-261/repo-alunos/`:

```bash
python -m pytest main/testes/test-bug-010-aula5-claude-md.py -v
```

Todos os testes devem passar. Os testes verificam o `CLAUDE.md` curado: número de linhas,
presença de referências a `agent_docs/`, ausência de ADRs inline e ausência de instruções
conflitantes sobre o mesmo tópico.

---

## Dica de abordagem

Consulte o tópico da aula sobre "progressive disclosure: detalhe em arquivos referenciados,
core minimal" — a regra prática é: se um leitor humano precisar rolar mais de uma tela para
encontrar a informação mais usada, o arquivo está grande demais. Mova o que é raro ou longo
para `agent_docs/`.

---

## Desafio pós-aula

Abra uma sessão nova do Claude Code no projeto com o `CLAUDE.md` curado e compare o número
de tokens usados no contexto inicial com o arquivo original (use `claude --debug` para
inspecionar). Documente a diferença em uma nota curta no `AGENTS.md` — isso torna o custo
de janela de contexto uma métrica rastreável do projeto.
