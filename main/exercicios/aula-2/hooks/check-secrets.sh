#!/usr/bin/env bash
# check-secrets.sh — stub do hook PreToolUse de bloqueio de secrets
# O aluno preenche os padrões durante a Aula 2.
# Exit 2 = bloqueia a operação no Claude Code.
#
# NOTA: este é o stub inicial. O aluno adiciona os padrões de regex aqui.

INPUT=$(cat)  # lê o payload do hook via stdin

# TODO: o aluno adiciona padrões de secrets aqui durante a Aula 2
# Exemplos de padrões a implementar:
#   'sk-[a-zA-Z0-9]{20,}'           # Anthropic / OpenAI API keys
#   'AKIA[0-9A-Z]{16}'              # AWS Access Key ID
#   'ghp_[a-zA-Z0-9]{36}'           # GitHub Personal Access Token
#   '-----BEGIN (RSA|EC) PRIVATE KEY-----'  # private keys PEM

PATTERNS=(
  # cole os padrões aqui
)

for pattern in "${PATTERNS[@]}"; do
  if echo "$INPUT" | grep -qE "$pattern"; then
    echo "BLOCKED: padrao de secret detectado: $pattern" >&2
    exit 2
  fi
done

exit 0
