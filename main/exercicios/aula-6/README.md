# Exercício — Aula 6: Agents, skills, plugins e MCP + limites, custos e governança dos LLMs

> Referência: Módulo 3 IH-261, CESAR 2026.1 — "Agents, skills, plugins e MCP + limites, custos e governança dos LLMs"

---

## Objetivo

Quero empacotar os workflows, subagents, hooks e slash commands construídos nas Aulas 1–5
em um plugin instalável do time — com MCP server configurado, calculadora de custo
documentada e avaliação de superfície de ataque.

---

## Contexto

Este é o projeto integrador do módulo. Você já construiu os componentes individuais nas
aulas anteriores: o slash command `/review` (Aula 1), o `security-reviewer` e o hook
PreToolUse de secrets (Aula 2), o subagent `system-mapper` e o workflow `/debug` (Aula 3),
o subagent de performance e os slash commands `/pr-ready` e `/fix-and-test` (Aulas 4–5).

Agora você vai organizar tudo isso em um plugin instalável (`dev-workflow-plugin/`) que
qualquer membro do time possa instalar seguindo apenas as instruções do próprio plugin.

A pasta `dev-workflow-plugin/` neste diretório contém a estrutura de scaffold. Preencha cada
componente:

**Plugin (`dev-workflow-plugin/`)**

```
dev-workflow-plugin/
├── README.md              ← instruções de instalação e uso (self-contained)
├── plugin.json            ← metadados do plugin
├── CLAUDE.md              ← instruções para o agente ao usar o plugin
├── AGENTS.md              ← convenções e comandos de build/test
├── .claude/
│   ├── commands/
│   │   ├── review.md      ← slash command /review (Aula 1)
│   │   ├── pr-ready.md    ← slash command /pr-ready (Aula 5)
│   │   └── fix-and-test.md← slash command /fix-and-test (Aula 5)
│   ├── skills/
│   │   └── security-review/
│   │       └── SKILL.md   ← skill encapsulando o security-reviewer (Aula 2)
│   └── subagents/
│       ├── code-reviewer.md
│       ├── security-reviewer.md
│       ├── system-mapper.md
│       └── performance-reviewer.md
├── hooks/
│   ├── check-secrets.sh   ← PreToolUse de secrets (Aula 2)
│   └── format-on-save.sh  ← PostToolUse de formatação (Aula 5)
├── mcp/
│   └── github-connector.json ← configuração do MCP server
├── settings.json          ← hooks registrados
├── cost-calculator.md     ← estimativa de custo por workflow
└── security-surface.md    ← avaliação de superfície de ataque
```

**MCP server**
Configure e teste um MCP server (GitHub ou filesystem). Demonstre pelo menos uma operação
de leitura num workflow real (ex.: `system-mapper` lendo arquivos via MCP filesystem).

**`cost-calculator.md`**
Estime o custo de tokens por workflow: tokens de entrada + saída por execução, número
estimado de execuções por semana, preço por token do modelo usado. Use premissas explícitas
— o objetivo é raciocinar sobre custo, não obter um número exato.

**`security-surface.md`**
Identifique pelo menos dois riscos de segurança do plugin (ex.: MCP com permissão de
escrita sem HITL, hook PostToolUse executando scripts externos). Para cada risco, descreva
o gate de HITL correspondente configurado no plugin.

---

## Critério de conclusão

O plugin não tem testes automatizados — a validação é funcional:

1. Siga as instruções de instalação do `dev-workflow-plugin/README.md` em uma pasta limpa.
   Se você precisar de passos não documentados, o README está incompleto.
2. Execute o slash command `/review` em um arquivo Python da sua escolha e confirme que o
   `review-report.md` é gerado com achados classificados por severidade.
3. Execute uma operação de leitura no MCP server configurado e confirme que o resultado
   aparece no output do workflow.
4. `cost-calculator.md` deve ter estimativa numérica com premissas explícitas.
5. `security-surface.md` deve identificar pelo menos dois riscos com gates de HITL descritos.

---

## Dica de abordagem

Comece pelo `README.md` do plugin — escreva as instruções de instalação antes de implementar
os componentes. Isso força você a pensar na experiência de quem instala, não apenas em quem
constrói. O mental model da aula: skill = receita, MCP = encanamento, subagent = especialista,
plugin = cozinha completa.

---

## Desafio pós-aula (projeto integrador)

Apresente o plugin para um colega do time que não participou do módulo. Peça que ele siga
apenas o `README.md` para instalar e rodar o `/review`. Documente os pontos onde ele ficou
preso — esses são os gaps de documentação do plugin. Corrija-os e faça um último commit
com a mensagem `docs: fecha gaps de onboarding identificados em revisão por par`.
