# security-checklist.md — Aula 2

> Template de checklist de segurança. O aluno preenche aplicando ao PR de exercício.

## PR revisado

- **Link do PR:** <!-- preencher -->
- **Data da revisão:** <!-- preencher -->
- **Revisor:** <!-- preencher -->

## OWASP Top 10 — checklist de verificação

| # | Categoria | Presente no PR? | Severidade | Observação |
|---|---|---|---|---|
| A01 | Broken Access Control | [ ] Sim / [ ] Não | | |
| A02 | Cryptographic Failures | [ ] Sim / [ ] Não | | |
| A03 | Injection (SQL, command, eval) | [ ] Sim / [ ] Não | | |
| A04 | Insecure Design | [ ] Sim / [ ] Não | | |
| A05 | Security Misconfiguration | [ ] Sim / [ ] Não | | |
| A06 | Vulnerable Components | [ ] Sim / [ ] Não | | |
| A07 | Auth & Session Failures | [ ] Sim / [ ] Não | | |
| A08 | Software & Data Integrity | [ ] Sim / [ ] Não | | |
| A09 | Logging & Monitoring Failures | [ ] Sim / [ ] Não | | |
| A10 | SSRF | [ ] Sim / [ ] Não | | |

## Padrões específicos de código gerado por IA

| Padrão | Detectado? | Localização |
|---|---|---|
| `eval` / `exec` com input externo | [ ] Sim / [ ] Não | |
| `pickle.loads` sem validação | [ ] Sim / [ ] Não | |
| SQL via f-string / concatenação | [ ] Sim / [ ] Não | |
| Secret hardcoded | [ ] Sim / [ ] Não | |
| Input externo sem sanitização | [ ] Sim / [ ] Não | |

## Achados críticos (requerem HITL)

<!-- Liste achados de severidade critical aqui. Estes bloqueiam o merge até revisão humana. -->

## Achados de triagem automatizada (low/medium)

<!-- Liste achados de severidade low/medium aqui. Adicionados ao relatório sem HITL. -->

## Cenário de falso negativo

<!-- Descreva um cenário que o security-reviewer NÃO detectaria sem contexto arquitetural adicional. -->
