# test-bug-008-009-aula4-refactor.py
#
# Testes de caracterizacao/repro para BUG-008 e BUG-009 (Aula 4 — refatoracao segura).
#
# BUG-008: _apply_filters tem complexidade O(n^2) — set(values) e reconstruido
#          a cada iteracao do loop externo em vez de ser pre-computado.
#          main (buggy):  set(values) dentro do loop de transacoes.
#          gabarito:      allowed_sets pre-computado fora do loop — O(n*k).
#
# BUG-009: generate_monthly_report silencia excecoes com bare except.
#          Anti-padrao: refatoracao que muda comportamento (propagar excecao -> engolir)
#          sem rede de testes de caracterizacao.
#          main (buggy):  try/except Exception -> transactions = [] (silencia ValueError).
#          gabarito:      excecao propagada normalmente.
#
# Comando de repro (versao buggy):
#   cd out/IH-261/repo-alunos
#   python -m pytest main/testes/test-bug-008-009-aula4-refactor.py -v
#
# Resultado esperado no main (buggy): FALHA
# Resultado esperado no gabarito:     PASSA
#
# Para testar o gabarito:
#   GABARITO=1 python -m pytest main/testes/test-bug-008-009-aula4-refactor.py -v

import os
import ast
import importlib.util
import pytest


def _load_module(path):
    spec = importlib.util.spec_from_file_location("legacy_module", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_BASE          = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_GABARITO_PATH = os.path.join(_BASE, "gabaritos", "exercicios", "aula-4", "legacy_module.py")
_MAIN_PATH     = os.path.join(_BASE, "main", "exercicios", "aula-4", "legacy_module.py")
_USE_GABARITO  = os.environ.get("GABARITO", "0") == "1"
_TARGET_PATH   = _GABARITO_PATH if _USE_GABARITO else _MAIN_PATH


def _get_source():
    with open(_TARGET_PATH, encoding="utf-8") as f:
        return f.read()


# ── BUG-008: complexidade O(n^2) em _apply_filters ────────────────────────────

class TestBug008ApplyFiltersComplexity:
    """
    BUG-008 — _apply_filters nao deve reconstruir set(values) dentro do loop de transacoes.
    O set deve ser pre-computado fora do loop (O(n) setup, O(1) lookup).

    FALHA no main: set(values) esta dentro do loop de transacoes.
    PASSA no gabarito: allowed_sets e pre-computado antes do loop.
    """

    def test_set_construction_outside_transaction_loop(self):
        """
        Analisa o AST de _apply_filters para verificar que a construcao do set
        nao ocorre dentro do loop principal de transacoes.
        """
        source = _get_source()
        tree = ast.parse(source)

        # Encontra a funcao _apply_filters
        apply_filters_node = None
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "_apply_filters":
                apply_filters_node = node
                break

        assert apply_filters_node is not None, "_apply_filters nao encontrada"

        # Procura o primeiro For loop (loop sobre transacoes)
        outer_for = None
        for child in ast.walk(apply_filters_node):
            if isinstance(child, ast.For):
                outer_for = child
                break

        assert outer_for is not None, "Loop em _apply_filters nao encontrado"

        # Dentro do loop externo, verifica se ha chamada a set()
        set_calls_inside_loop = []
        for child in ast.walk(outer_for):
            if isinstance(child, ast.Call):
                func = child.func
                if isinstance(func, ast.Name) and func.id == "set":
                    set_calls_inside_loop.append(child)

        assert len(set_calls_inside_loop) == 0, (
            f"BUG-008: set() e chamado {len(set_calls_inside_loop)} vez(es) "
            "dentro do loop de transacoes — O(n^2). "
            "Pre-compute os sets antes do loop externo."
        )

    def test_apply_filters_correct_result(self):
        """_apply_filters deve retornar apenas transacoes que passam pelo filtro."""
        mod = _load_module(_TARGET_PATH)
        gen = mod.ReportGenerator()
        transactions = [
            {"id": 1, "type": "credit", "amount": 100},
            {"id": 2, "type": "debit",  "amount": 50},
            {"id": 3, "type": "credit", "amount": 200},
        ]
        filters = {"type": ["credit"]}
        result = gen._apply_filters(transactions, filters)
        assert len(result) == 2
        assert all(t["type"] == "credit" for t in result)

    def test_apply_filters_no_match_returns_empty(self):
        """_apply_filters com filtro que nao casa deve retornar lista vazia."""
        mod = _load_module(_TARGET_PATH)
        gen = mod.ReportGenerator()
        transactions = [{"id": 1, "type": "credit", "amount": 100}]
        filters = {"type": ["debit"]}
        result = gen._apply_filters(transactions, filters)
        assert result == []


# ── BUG-009: bare except silencia excecao de _fetch_transactions ──────────────

class TestBug009BareExceptSilencesError:
    """
    BUG-009 — generate_monthly_report nao deve capturar (e silenciar) excecoes
    de _fetch_transactions. A excecao deve ser propagada ao chamador.

    FALHA no main: try/except Exception engole ValueError de datas invalidas.
    PASSA no gabarito: excecao propagada.
    """

    def test_invalid_dates_raise_value_error(self):
        """
        Datas invalidas (start > end) devem levantar ValueError.
        Na versao buggy, a excecao e silenciada e o relatorio retorna dados vazios.
        """
        mod = _load_module(_TARGET_PATH)
        gen = mod.ReportGenerator()

        with pytest.raises(ValueError, match="start_date"):
            gen.generate_monthly_report(
                start_date="2024-12-01",
                end_date="2024-01-01",  # end < start — invalido
            )

    def test_no_bare_except_in_generate_monthly_report(self):
        """
        generate_monthly_report nao deve ter try/except que captura Exception
        genericamente (bare except ou 'except Exception').
        """
        source = _get_source()
        tree = ast.parse(source)

        bare_excepts = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "generate_monthly_report":
                for child in ast.walk(node):
                    if isinstance(child, ast.ExceptHandler):
                        # ExceptHandler com type=None e bare except
                        # ExceptHandler com type=Name(id='Exception') e captura ampla demais
                        if child.type is None:
                            bare_excepts.append("bare except")
                        elif isinstance(child.type, ast.Name) and child.type.id == "Exception":
                            bare_excepts.append("except Exception")

        assert len(bare_excepts) == 0, (
            f"BUG-009: generate_monthly_report contem {bare_excepts} — "
            "excecoes de _fetch_transactions estao sendo silenciadas. "
            "Anti-padrao de refatoracao: mudanca de comportamento sem testes."
        )

    def test_valid_dates_return_report(self):
        """Datas validas devem retornar relatorio sem excecao."""
        mod = _load_module(_TARGET_PATH)
        gen = mod.ReportGenerator()
        result = gen.generate_monthly_report(
            start_date="2024-01-01",
            end_date="2024-01-31",
        )
        assert result is not None
        assert "summary" in result
