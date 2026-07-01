# Exercício — Aula 2: Segurança e detecção de vulnerabilidades assistida por IA

> Referência: Módulo 3 IH-261, CESAR 2026.1 — "Segurança e detecção de vulnerabilidades assistida por IA"

---

## Objetivo

Quero usar um subagent `security-reviewer` para varrer uma aplicação em busca de padrões
inseguros do OWASP Top 10 e configurar um hook PreToolUse que bloqueie commits com secrets
reais — tornando a verificação de segurança parte do workflow, não um passo manual opcional.

---

## Contexto

O arquivo `vulnerable_app.py` nesta pasta simula uma aplicação Python com código gerado por
IA que contém padrões inseguros típicos. Sua tarefa é:

1. Criar um subagent `security-reviewer` (em `.claude/commands/`) que inspecione o arquivo
   e classifique as vulnerabilidades por severidade.
2. Configurar um hook PreToolUse no `settings.json` que bloqueie qualquer escrita de arquivo
   contendo os prefixos `AKIA`, `sk-` ou `ghp_` (saída com `exit 2`).
3. Corrigir as vulnerabilidades encontradas em `vulnerable_app.py` até que a suite de testes
   passe.
4. Aplicar o `security-checklist.md` ao PR de exercício e documentar um cenário de falso
   negativo que o subagent não detectaria sem contexto arquitetural adicional.

---

## Critério de conclusão

A suite de testes que valida sua solução está em:

```
main/testes/test-bug-004-006-aula2-security.py
```

Execute de dentro de `out/IH-261/repo-alunos/`:

```bash
python -m pytest main/testes/test-bug-004-006-aula2-security.py -v
```

Todos os testes devem passar. Os testes verificam se os padrões inseguros foram eliminados
do módulo — queries parametrizadas em vez de interpolação, allowlist em vez de `eval()`,
validação de origem em vez de desserialização cega.

---

## Dica de abordagem

Consulte o tópico da aula sobre "padrões inseguros típicos de código gerado por IA": SQL
via f-string, `eval()` com input externo e `pickle.loads()` sem validação de origem são
as três categorias a revisar neste módulo.

---

## Desafio pós-aula

Adicione ao hook PreToolUse um segundo padrão: bloqueie também variáveis de ambiente com
nomes `*_SECRET` ou `*_PASSWORD` sendo escritas inline em arquivos `.py`. Documente a
decisão de design no `security-checklist.md` — por que o hook usa `exit 2` em vez de
apenas logar o aviso.
