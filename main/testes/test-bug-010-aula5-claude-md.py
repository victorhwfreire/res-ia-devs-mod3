# test-bug-010-aula5-claude-md.py
#
# Testes de caracterizacao/repro para BUG-010 (Aula 5 — instrucoes persistentes).
#
# BUG-010: CLAUDE.md do exercicio aula-5 viola as boas praticas:
#   (a) Mais de 150 linhas (arquivo inflado tem 215+).
#   (b) Nenhuma referencia especifica a arquivos em agent_docs/ (sem progressive disclosure).
#   (c) ADRs longos escritos inline (deveriam estar em agent_docs/decisions/).
#   (d) Regras redundantes/conflitantes: instrucoes contraditórias sobre Optional[X] vs X | None.
#
# Categoria: Anti-padrao de CLAUDE.md (acumular regra a cada erro, sem curadoria)
# Topico spec: "Curadoria de CLAUDE.md enxuto (< ~150-200 linhas) — menos e mais"
#              "Progressive disclosure: detalhe em arquivos referenciados, core minimal"
#              "Anti-padrao: acumular regra a cada erro; curadoria humana > geracao automatica"
#
# Comando de repro (versao buggy):
#   cd out/IH-261/repo-alunos
#   python -m pytest main/testes/test-bug-010-aula5-claude-md.py -v
#
# Resultado esperado no main (buggy): FALHA
# Resultado esperado no gabarito:     PASSA
#
# Para testar o gabarito:
#   GABARITO=1 python -m pytest main/testes/test-bug-010-aula5-claude-md.py -v

import os
import re
import pytest


_BASE          = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_GABARITO_PATH = os.path.join(_BASE, "gabaritos", "exercicios", "aula-5", "CLAUDE.md")
_MAIN_PATH     = os.path.join(_BASE, "main", "exercicios", "aula-5", "CLAUDE.md")
_USE_GABARITO  = os.environ.get("GABARITO", "0") == "1"
_TARGET_PATH   = _GABARITO_PATH if _USE_GABARITO else _MAIN_PATH

_LINE_LIMIT = 150  # limite recomendado pelo spec


def _read_claude_md():
    with open(_TARGET_PATH, encoding="utf-8") as f:
        return f.read()


def _read_non_comment_lines():
    """Retorna linhas do CLAUDE.md que nao sao linhas de comentario Python (#)."""
    with open(_TARGET_PATH, encoding="utf-8") as f:
        return [line for line in f if not line.lstrip().startswith("#")]


def _count_lines():
    with open(_TARGET_PATH, encoding="utf-8") as f:
        return sum(1 for _ in f)


# ── BUG-010(a): numero de linhas ──────────────────────────────────────────────

class TestBug010LineCount:
    """
    BUG-010(a) — CLAUDE.md deve ter no maximo 150 linhas.

    FALHA no main (buggy): arquivo tem 215+ linhas.
    PASSA no gabarito:     arquivo tem <= 150 linhas.
    """

    def test_claude_md_line_count_within_limit(self):
        """CLAUDE.md deve ter <= 150 linhas."""
        count = _count_lines()
        assert count <= _LINE_LIMIT, (
            f"BUG-010(a): CLAUDE.md tem {count} linhas — limite e {_LINE_LIMIT}. "
            "Anti-padrao: acumulo de regras sem curadoria. "
            "Mova detalhes para agent_docs/ e mantenha o core minimal."
        )


# ── BUG-010(b): progressive disclosure ───────────────────────────────────────

class TestBug010ProgressiveDisclosure:
    """
    BUG-010(b) — CLAUDE.md deve referenciar arquivos especificos em agent_docs/.

    FALHA no main (buggy): nenhuma referencia a arquivo especifico em agent_docs/.
                           (mencoes em linhas de comentario nao contam)
    PASSA no gabarito:     contem 'agent_docs/coding-conventions.md' e similares.
    """

    def test_references_specific_agent_docs_files(self):
        """
        CLAUDE.md deve ter pelo menos um link para arquivo especifico em agent_docs/.
        Linhas de comentario (iniciadas com #) nao contam como referencia real.
        """
        # Filtra linhas de comentario para nao contar mencoes do bloco de bug-description
        non_comment_content = "".join(_read_non_comment_lines())
        has_specific_file = bool(
            re.search(r"agent_docs/\S+\.(md|yaml|json)", non_comment_content)
        )
        assert has_specific_file, (
            "BUG-010(b): CLAUDE.md nao contem referencia a arquivo especifico em agent_docs/ "
            "(ex.: 'agent_docs/coding-conventions.md'). "
            "Anti-padrao: todas as regras inline sem progressive disclosure."
        )

    def test_no_excessive_inline_rule_sections(self):
        """
        CLAUDE.md com progressive disclosure nao deve ter mais de 4 secoes de regras inline.
        Versao inflada tem 10+ secoes (codigo, nomenclatura, commit, seguranca, performance,
        documentacao, teste, deploy, revisao, historico).
        """
        non_comment_lines = _read_non_comment_lines()
        content = "".join(non_comment_lines)
        # Conta secoes de nivel 2 (## ) que contem a palavra "Regras" ou "Rules"
        rule_sections = re.findall(r"^##\s+Regras\b", content, re.MULTILINE | re.IGNORECASE)
        assert len(rule_sections) <= 2, (
            f"BUG-010(b): {len(rule_sections)} secoes de regras inline encontradas. "
            "Com progressive disclosure, no maximo 1-2 secoes de alto nivel devem estar aqui; "
            "o detalhe vai em agent_docs/."
        )


# ── BUG-010(c): ADRs inline ───────────────────────────────────────────────────

class TestBug010InlineAdrs:
    """
    BUG-010(c) — ADRs nao devem estar inline no CLAUDE.md.
    Devem ser delegados a agent_docs/decisions/.

    FALHA no main (buggy): secao com ADR-001, ADR-002, ADR-003 completos inline.
    PASSA no gabarito:     sem secao de ADRs inline.
    """

    def test_no_inline_adr_entries(self):
        """CLAUDE.md nao deve ter entradas de ADR completas (### ADR-NNN: + campos)."""
        content = _read_claude_md()
        # Detecta padrao de ADR inline: "### ADR-NNN" seguido de "**Data:**" em linha proxima
        inline_adr_pattern = re.compile(
            r"###\s+ADR-\d+.*\n(?:.*\n){0,3}.*\*\*Data:\*\*",
            re.MULTILINE
        )
        matches = inline_adr_pattern.findall(content)
        assert len(matches) == 0, (
            f"BUG-010(c): {len(matches)} ADR(s) inline encontrado(s). "
            "ADRs devem estar em agent_docs/decisions/, nao inline no CLAUDE.md."
        )

    def test_no_status_approved_inline(self):
        """
        Campo '**Status:** Aprovado' e caracteristico de ADR inline.
        Nao deve aparecer no CLAUDE.md.
        """
        non_comment_content = "".join(_read_non_comment_lines())
        assert "**Status:** Aprovado" not in non_comment_content, (
            "BUG-010(c): campo '**Status:** Aprovado' indica ADR inline. "
            "Mova para agent_docs/decisions/."
        )


# ── BUG-010(d): regras redundantes / conflitantes ────────────────────────────

class TestBug010RedundantRules:
    """
    BUG-010(d) — CLAUDE.md nao deve ter regras contraditórias sobre o mesmo topico.

    FALHA no main (buggy): instrui usar Optional[X] E instrui usar X | None
                           (linhas 43-44 do arquivo buggy, sem reconciliacao).
    PASSA no gabarito:     apenas uma convencao, ou nenhuma (delegada a agent_docs/).
    """

    def test_no_contradictory_type_hint_rules(self):
        """
        Nao deve haver instrucoes contraditórias sobre Optional[X] vs X | None
        sem texto explicito de reconciliacao ('em vez de', 'substituido por', etc.).
        """
        # Usa linhas sem comentario para nao capturar mencoes do bloco de bug-description
        non_comment_content = "".join(_read_non_comment_lines())

        has_optional_rule  = bool(re.search(r"Optional\[", non_comment_content))
        has_pipe_none_rule = bool(re.search(r"\|\s*None", non_comment_content))

        if has_optional_rule and has_pipe_none_rule:
            # Se ambas aparecem, deve haver texto de reconciliacao
            reconciliation = re.search(
                r"(em vez de|instead of|substituido|deprecated|nao use.*Optional|prefira.*\|)",
                non_comment_content,
                re.IGNORECASE
            )
            assert reconciliation is not None, (
                "BUG-010(d): CLAUDE.md instrui usar Optional[X] E X | None "
                "sem reconciliar a contradicao. "
                "Anti-padrao: regras conflitantes confundem o agente. "
                "Escolha uma convencao e remova a outra."
            )
