# IH-261 — Módulo 3: Qualidade, Segurança e Autonomia com Claude Code
## IA para Devs · CESAR 2026.1

Bem-vindo ao repositório de exercícios do Módulo 3. Este é o espaço onde você trabalha durante e entre as aulas.

---

## Layout do repositório

```
main/
├── README.md              # este arquivo
├── CLAUDE.md              # contexto persistente do repositório para o Claude Code
├── AGENTS.md              # instrução interoperável (Cursor, Aider, etc.)
├── .gitignore
└── exercicios/
    ├── aula-1/            # Code review, smells e qualidade
    ├── aula-2/            # Segurança e vulnerabilidades
    ├── aula-3/            # Sistemas legados e debugging
    ├── aula-4/            # Refatoração segura e performance
    ├── aula-5/            # Instruções persistentes e workflows
    └── aula-6/            # Agents, skills, plugins e MCP
```

> **Nota:** a árvore `gabaritos/` existe no repositório do instrutor mas **não é entregue ao aluno**. Ela é o oráculo de grading usado pelo instrutor e pelo `qa-reviewer` para verificar os artefatos de cada aula.

---

## Pré-requisitos

- Conclusão dos Módulos 1 e 2 do curso IA para Devs (CESAR 2026.1).
- **Claude Code 2.1** instalado e autenticado: `claude --version` deve retornar `2.1.x`.
- Git instalado: `git --version`.
- Conta Anthropic ativa com acesso ao Claude Code 2.1 (confirme o plano/tier com o instrutor).
- Editor de código configurado (VS Code recomendado; Claude Code integra via extensão).
- Acesso à organização CESAR no GitHub (para exercícios de PR e code review).

### Smoke test (execute antes da Aula 1)

```bash
claude --version           # deve retornar 2.1.x
claude "Olá, responda OK"  # deve retornar resposta curta
```

---

## Como começar

```bash
# Clone o repositório (URL fornecida pelo instrutor)
git clone <URL-do-repositorio>
cd IH-261-modulo-3

# Crie sua branch de trabalho
git checkout -b aluno/<seu-nome>
```

---

## Fluxo por aula

1. Leia o `exercicios/aula-<n>/README.md` — contém o enunciado e a checklist de entregáveis.
2. Trabalhe nos arquivos de exercício dentro de `exercicios/aula-<n>/`.
3. Alguns exercícios contêm código legado a ser corrigido ou analisado — o enunciado deixa claro o que é esperado.
4. Ao terminar, abra um PR da sua branch para `main` com os artefatos da aula.
5. O instrutor revisa os PRs usando o próprio slash command `/review` construído na Aula 1 (dogfood).

### Entrega de artefatos

- Artefatos de aula podem ser reentregues até 48 horas após a aula correspondente.
- O projeto integrador (Aula 6) não tem reentrega — o prazo é a própria Aula 6.

---

## Cronograma

| Aula | Data | Título |
|---|---|---|
| 1 | 01/07/2026 (Qua) | Code review, smells e qualidade de código com IA |
| 2 | 06/07/2026 (Seg) | Segurança e detecção de vulnerabilidades assistida por IA |
| 3 | 08/07/2026 (Qua) | Sistemas legados: entendimento e debugging com IA |
| 4 | 13/07/2026 (Seg) | Refatoração segura, eficiência e performance com IA |
| 5 | 15/07/2026 (Qua) | Instruções persistentes e workflows com Claude |
| 6 | 20/07/2026 (Seg) | Agents, skills, plugins e MCP + limites, custos e governança |

Horário: 10h–12h (120 min por aula).

---

## Dúvidas

Entre em contato com o instrutor antes da primeira aula se qualquer etapa do setup falhar.
