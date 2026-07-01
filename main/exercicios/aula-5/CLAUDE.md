# CLAUDE.md — Exercicio Aula 5: Instrucoes Persistentes
#
# BUG-010: este arquivo viola as boas praticas de CLAUDE.md:
#   - 240+ linhas (limite recomendado: < 150)
#   - Regras redundantes e conflitantes
#   - ADRs longos inline (deveriam estar em agent_docs/)
#   - Sem progressive disclosure (nenhuma referencia a agent_docs/)
#   - Acumulo de regras a cada incidente, sem curadoria
#
# O exercicio da Aula 5 e curar este arquivo para <= 150 linhas.

## O que e este projeto

Repositorio de exercicios do Modulo 3 do curso "IA para Devs" (IH-261, CESAR 2026.1).
Tema: Qualidade, Seguranca e Autonomia com Claude Code.
Este repositorio contem todos os exercicios das aulas 1 a 6 organizados em pastas.
Cada pasta de aula contem um README com as instrucoes detalhadas do exercicio.
O aluno deve ler o README antes de comecar qualquer exercicio.
Consulte o README.md raiz para orientacoes gerais sobre o modulo.
Nao confunda este CLAUDE.md com o CLAUDE.md raiz do repositorio.
Este arquivo e especifico para o exercicio da Aula 5.

## Ferramenta base

- Claude Code 2.1 e a ferramenta base do modulo.
- Use `claude --version` para verificar a versao instalada.
- A versao deve ser 2.1.x ou superior para todos os recursos funcionarem.
- Se a versao for inferior a 2.1, atualize antes de continuar.
- Recursos usados: hooks, subagents, skills, plugins, slash commands.
- Hooks requerem Claude Code >= 2.0.
- Subagents requerem Claude Code >= 2.1.
- Skills requerem Claude Code >= 2.1.
- Plugins requerem Claude Code >= 2.1.
- MCP requer Claude Code >= 2.1.
- Slash commands requerem Claude Code >= 1.5.

## Regras de codigo

- Use Python 3.11 ou superior.
- Nao use Python 2.
- Use type hints em todas as funcoes publicas.
- Nao use `Any` como type hint sem justificativa.
- Use `Optional[X]` em vez de `X | None` para compatibilidade com Python 3.9.
- Na verdade, use `X | None` porque estamos em Python 3.11+.
- Use dataclasses para objetos de dados simples.
- Nao use namedtuple; use dataclass.
- Use `@dataclass(frozen=True)` para objetos imutaveis.
- Nao use `@dataclass(frozen=True)` quando precisar de mutabilidade (maioria dos casos).
- Prefira funcoes puras quando possivel.
- Evite efeitos colaterais em funcoes de calculo.
- Use `logging` em vez de `print` para debug.
- Nao use `print` em codigo de producao.
- Use `logger = logging.getLogger(__name__)` no topo de cada modulo.
- Configure o nivel de log via variavel de ambiente `LOG_LEVEL`.
- Nao hardcode o nivel de log como `logging.DEBUG` no codigo.
- Use `logger.debug()` para mensagens de depuracao.
- Use `logger.info()` para eventos normais.
- Use `logger.warning()` para situacoes inesperadas mas recuperaveis.
- Use `logger.error()` para erros que nao interrompem o programa.
- Use `logger.critical()` para erros que interrompem o programa.
- Nao use `logger.exception()` fora de blocos except.
- Sempre use `logger.exception()` dentro de blocos except para capturar stack trace.
- Nao use bare except.
- Sempre especifique o tipo da excecao no except.
- Nao capture `BaseException` sem re-lancar.
- Nao capture `Exception` sem re-lancar, a menos que seja ponto de entrada.
- Docstrings em portugues para funcoes publicas.
- Comentarios em portugues.
- Nomes de variaveis em ingles (snake_case).
- Nomes de classes em ingles (PascalCase).
- Nomes de constantes em ingles (UPPER_SNAKE_CASE).
- Nomes de arquivos em ingles (snake_case).
- Nomes de pastas em ingles (kebab-case).
- Na verdade, pastas de exercicios usam kebab-case em portugues (aula-1, aula-2...).

## Regras de nomenclatura

- Funcoes: snake_case, verbos no imperativo (ex.: `calculate_total`, `get_user`).
- Metodos privados: prefixo `_` (ex.: `_validate_input`).
- Metodos protegidos: prefixo `_` (mesmo prefixo dos privados — Python nao distingue).
- Metodos publicos: sem prefixo.
- Classes: PascalCase, substantivos (ex.: `OrderProcessor`, `PaymentGateway`).
- Modulos: snake_case (ex.: `order_processor.py`).
- Pacotes: snake_case sem hifens.
- Constantes de modulo: UPPER_SNAKE_CASE.
- Variaveis de loop: nomes descritivos (nao use `i`, `j`, `k` exceto em indice matematico).
- Parametros de funcao: nomes descritivos (nao use `x`, `y`, `z` exceto em matematica).
- Retornos implicitos None: explicite `return None` quando a funcao pode retornar None.

## Regras de commit

- Prefixos convencionais: feat:, fix:, docs:, refactor:, test:, chore:.
- Mensagem no imperativo: "adiciona validacao de input" nao "adicionei validacao".
- Corpo do commit explica o porque, nao o que (o diff ja mostra o que).
- Nao commite arquivos gerados (*.pyc, __pycache__, .env, etc.).
- Use .gitignore para excluir arquivos gerados.
- Nao commite secrets — o hook PreToolUse bloqueia padroes conhecidos.
- Um commit por mudanca logica.
- Nao acumule mudancas nao relacionadas em um commit.
- Escreva testes antes de commitar codigo de producao (quando possivel).
- Confirme que os testes passam antes de commitar.
- Nao force push em branches compartilhadas.
- Use `git commit --amend` apenas em commits nao publicados.
- Use `git rebase -i` apenas em commits nao publicados.

## Regras de seguranca

- Nunca hardcode secrets (API keys, passwords, tokens) no codigo.
- Use variaveis de ambiente para secrets.
- Use `.env` com python-dotenv em desenvolvimento.
- Nunca commite arquivos `.env` com secrets reais.
- Use `.env.example` com valores placeholder para documentar as variaveis necessarias.
- Valide e sanitize todo input externo antes de usar.
- Nunca use `eval()` ou `exec()` com input externo.
- Nunca use `pickle.loads()` em dados nao confiáveis sem validacao HMAC.
- Nunca monte queries SQL via f-string ou concatenacao com input externo.
- Use queries parametrizadas (cursor.execute("... WHERE x = ?", (value,))).
- Valide URLs antes de fazer requisicoes HTTP (allowlist de dominios).
- Nao exponha stack traces ao usuario final.
- Use HTTPS em todas as chamadas de API externas.
- Revise dependencias com `pip audit` antes de cada release.
- Use versoes fixas de dependencias em requirements.txt.
- Atualize dependencias regularmente para corrigir CVEs conhecidos.

## Regras de performance

- Evite nested loops O(n^2) quando ha alternativa O(n log n) ou O(n).
- Pre-compute sets e dicts para lookup O(1) em vez de busca linear O(n).
- Nao faca queries N+1 — busque dados em batch.
- Use paginacao em queries que podem retornar muitos registros.
- Meça antes de otimizar — use cProfile ou timeit.
- Documente complexidade algorítmica em funcoes com mais de 10 linhas de logica.
- Evite operacoes blocking em loops (I/O, sleep, requests).
- Use asyncio para I/O concorrente quando performance e critica.

## Regras de documentacao

- Todo modulo publico deve ter docstring explicando o proposito.
- Toda funcao publica deve ter docstring com parametros e retorno.
- Docstrings em portugues.
- Use formato Google Style para docstrings (Args:, Returns:, Raises:).
- Nao duplique o que o codigo ja diz — docstring explica o porque, nao o que.
- Mantenha docstrings atualizadas quando o codigo muda.
- README.md de cada aula explica o objetivo, pre-requisitos e passos.
- Nao crie documentacao que nao sera mantida.

## Regras de teste

- Escreva testes antes de modificar codigo legado (testes de caracterizacao).
- Todos os testes devem passar antes de commitar.
- Nao desative testes existentes sem justificativa documentada.
- Use pytest como framework de testes.
- Nao use unittest.TestCase (use classes pytest puras).
- Um arquivo de teste por modulo: `test_<modulo>.py`.
- Nomes de teste descritivos: `test_<funcao>_<cenario>_<resultado_esperado>`.
- Use fixtures pytest para setup de dados reutilizaveis.
- Nao use sleep() em testes — use mocks para tempo.
- Cobertura minima: 80% de linhas para codigo novo.
- Nao comprometa cobertura por codigo gerado ou stubs.

## Regras de deploy

- Nao faca deploy sem testes verdes.
- Nao faca deploy sem revisao de seguranca para achados high/critical.
- Use variaveis de ambiente para configuracao de ambiente (dev, staging, prod).
- Nao hardcode URLs de ambiente no codigo.
- Documente o processo de rollback antes de cada deploy.
- Use feature flags para mudancas de alto risco.
- Monitore metricas de erro apos cada deploy.

## Regras de revisao de codigo

- Todo PR deve ser revisado por pelo menos um outro desenvolvedor.
- Use o slash command /review para revisao assistida por IA antes de solicitar revisao humana.
- Achados critical e high requerem HITL — nao automatize o julgamento.
- Achados low e medium podem ser automatizados no relatorio.
- Nao aprove PRs com testes quebrados.
- Nao aprove PRs com achados critical nao resolvidos.
- Revise o diff, nao apenas o arquivo completo.
- Comente o porque de cada pedido de mudanca, nao apenas o que mudar.
- Use o slash command /fix-and-test para aplicar correcoes de achados.

## Historico de decisoes (ADRs)

### ADR-001: Python como linguagem dos exercicios

**Data:** 2026-01-15
**Status:** Aprovado
**Contexto:** O modulo usa Python para exercicios de code review e refatoracao porque a maioria
do publico-alvo (engenheiros CESAR) ja usa Python em projetos internos. Alternativas consideradas:
TypeScript, Java, Go.
**Decisao:** Python 3.11+ com pytest para testes. Type hints obrigatorios.
**Consequencias:** Exercicios sao mais acessiveis ao publico-alvo. Perde oportunidade de expor
os alunos a sistemas de tipos estaticos mais ricos (TypeScript, Rust).

### ADR-002: pytest em vez de unittest

**Data:** 2026-01-20
**Status:** Aprovado
**Contexto:** Dois frameworks de teste Python amplamente usados. Unittest faz parte da stdlib;
pytest e mais expressivo e tem melhor integracao com fixtures.
**Decisao:** pytest. Sem unittest.TestCase.
**Consequencias:** Menos boilerplate. Dependencia externa (pytest) necessaria.
Alunos familiarizados so com unittest podem precisar de curva de aprendizado.

### ADR-003: Claude Code 2.1 como version floor

**Data:** 2026-02-01
**Status:** Aprovado
**Contexto:** Hooks PostToolUse/PreToolUse, subagents e skills requerem versao >= 2.1.
Versoes anteriores nao suportam todos os recursos dos exercicios.
**Decisao:** Version floor 2.1. Documentado em ferramenta_base.versao no spec.
**Consequencias:** Alunos com versao anterior precisam atualizar. Risco de tool-rot se
a API de hooks mudar em versoes futuras (mitigado pelo version-pin no bug-manifest).
