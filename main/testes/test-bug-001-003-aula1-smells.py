# test-bug-001-003-aula1-smells.py
#
# Testes de caracterizacao/repro para BUG-001, BUG-002, BUG-003 (Aula 1 — code smells).
#
# BUG-001: calculate_discount aceita 7 parametros primitivos (Long Method / Data Clumps).
#          Gabarito: recebe DiscountRequest com os campos agrupados.
# BUG-002: process_order e calculate_discount contem codigo morto.
#          Gabarito: sem branches inalcancaveis.
# BUG-003: generate_report duplica a logica de formatacao inline em vez de usar helper.
#          Gabarito: usa _format_row() unico.
#
# Comando de repro (versao buggy — main):
#   cd out/IH-261/repo-alunos
#   python -m pytest main/testes/test-bug-001-003-aula1-smells.py -v
#
# Resultado esperado no main (buggy): FALHA nos testes de interface da API
# Resultado esperado no gabarito:     PASSA
#
# Para testar o gabarito:
#   GABARITO=1 python -m pytest main/testes/test-bug-001-003-aula1-smells.py -v

import sys
import os
import re
import inspect
import ast
import importlib.util
import pytest


def _load_module(path):
    """Carrega um modulo Python a partir de um caminho absoluto."""
    spec = importlib.util.spec_from_file_location("sample_code", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# Resolve qual versao testar
_BASE          = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_GABARITO_PATH = os.path.join(_BASE, "gabaritos", "exercicios", "aula-1", "sample_code.py")
_MAIN_PATH     = os.path.join(_BASE, "main", "exercicios", "aula-1", "sample_code.py")

_USE_GABARITO = os.environ.get("GABARITO", "0") == "1"
_TARGET_PATH  = _GABARITO_PATH if _USE_GABARITO else _MAIN_PATH


# ── BUG-001: assinatura de calculate_discount ──────────────────────────────────

class TestBug001LongMethodSignature:
    """
    BUG-001 — calculate_discount deve aceitar UM objeto (DiscountRequest),
    nao 7 parametros primitivos separados.

    FALHA no main (buggy): a funcao tem 7 parametros primitivos.
    PASSA no gabarito:     a funcao aceita um unico DiscountRequest.
    """

    def test_calculate_discount_accepts_single_request_object(self):
        """A funcao deve ter no maximo 1 parametro (request)."""
        mod = _load_module(_TARGET_PATH)
        func = getattr(mod, "calculate_discount", None)
        assert func is not None, "calculate_discount nao encontrada"
        sig = inspect.signature(func)
        params = list(sig.parameters.keys())
        # Versao correta: apenas 'request' (1 parametro)
        # Versao buggy:   price, user_type, is_member, years_of_membership,
        #                 has_coupon, coupon_code, coupon_value (7 parametros)
        assert len(params) == 1, (
            f"BUG-001: calculate_discount deve ter 1 parametro (DiscountRequest), "
            f"mas tem {len(params)}: {params}"
        )

    def test_calculate_discount_parameter_named_request(self):
        """O parametro unico deve se chamar 'request'."""
        mod = _load_module(_TARGET_PATH)
        func = getattr(mod, "calculate_discount", None)
        assert func is not None
        sig = inspect.signature(func)
        params = list(sig.parameters.keys())
        assert params[0] == "request", (
            f"BUG-001: parametro esperado 'request', encontrado '{params[0]}'"
        )

    def test_DiscountRequest_class_exists(self):
        """O modulo deve exportar a classe DiscountRequest."""
        mod = _load_module(_TARGET_PATH)
        assert hasattr(mod, "DiscountRequest"), (
            "BUG-001: classe DiscountRequest nao encontrada — "
            "parametros primitivos nao foram agrupados em objeto"
        )

    def test_calculate_discount_computes_vip_discount_via_object(self):
        """Calculo de desconto VIP deve funcionar ao passar DiscountRequest."""
        mod = _load_module(_TARGET_PATH)
        DiscountRequest = getattr(mod, "DiscountRequest", None)
        assert DiscountRequest is not None, "DiscountRequest nao existe (BUG-001)"
        req = DiscountRequest(
            price=100.0,
            user_type="vip",
            is_member=False,
            years_of_membership=0,
        )
        result = mod.calculate_discount(req)
        assert result == pytest.approx(20.0), (
            f"Desconto VIP esperado 20.0, obtido {result}"
        )


# ── BUG-002: dead code detectavel via AST ──────────────────────────────────────

class TestBug002DeadCode:
    """
    BUG-002 — process_order e calculate_discount nao devem conter branches inalcancaveis
    (ex.: 'if False:', 'if total < 0:' apos garantia de soma positiva).

    FALHA no main (buggy): presenca de 'if False:' e branches mortos.
    PASSA no gabarito:     sem branches inalcancaveis.
    """

    def _get_source(self):
        with open(_TARGET_PATH, encoding="utf-8") as f:
            return f.read()

    def test_no_if_false_literal(self):
        """Nenhum 'if False:' deve aparecer no codigo — e codigo morto explicito."""
        source = self._get_source()
        tree = ast.parse(source)
        if_false_nodes = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.If)
            and isinstance(node.test, ast.Constant)
            and node.test.value is False
        ]
        assert len(if_false_nodes) == 0, (
            f"BUG-002: encontrado 'if False:' em {len(if_false_nodes)} lugar(es) — codigo morto"
        )

    def test_no_dead_negative_total_branch(self):
        """Nao deve haver branch 'if total < 0' apos soma de precos positivos."""
        source = self._get_source()
        assert "total < 0" not in source, (
            "BUG-002: branch 'if total < 0' e codigo morto em process_order"
        )

    def test_process_order_valid(self):
        """process_order deve retornar status ok para pedido valido."""
        mod = _load_module(_TARGET_PATH)
        order = {
            "order_id": "ORD-1",
            "customer_id": "CUST-1",
            "items": [{"price": 50.0, "qty": 2}],
        }
        result = mod.process_order(order)
        assert result["status"] == "ok"
        assert result["total"] == pytest.approx(100.0)


# ── BUG-003: duplicacao de logica em generate_report ──────────────────────────

class TestBug003DuplicatedLogic:
    """
    BUG-003 — generate_report nao deve duplicar a logica de formatacao inline.
    Deve usar um helper (_format_row) unico.

    FALHA no main (buggy): 4 branches if/elif com f-strings '{key}: {value}' duplicadas.
    PASSA no gabarito:     usa _format_row() sem duplicacao.
    """

    def test_format_row_helper_exists(self):
        """O modulo deve exportar _format_row como helper reutilizavel."""
        mod = _load_module(_TARGET_PATH)
        assert hasattr(mod, "_format_row"), (
            "BUG-003: _format_row nao encontrado — logica de formatacao esta duplicada inline"
        )

    def test_generate_report_uses_format_row(self):
        """generate_report deve usar _format_row em vez de duplicar o padrao inline."""
        source = ""
        with open(_TARGET_PATH, encoding="utf-8") as f:
            source = f.read()
        # Conta quantas vezes o padrao f"{key}: {value}" aparece como literal inline
        # Na versao buggy aparece 4+ vezes; na versao correta, 0 (esta em _format_row)
        inline_fmt_count = len(re.findall(r'f["\'].*\{key\}.*:\s*\{value\}', source))
        assert inline_fmt_count <= 1, (
            f"BUG-003: padrao de formatacao '{{key}}: {{value}}' duplicado {inline_fmt_count} vezes — "
            "extraia para _format_row()"
        )

    def test_generate_report_output(self):
        """generate_report deve retornar linhas no formato 'chave: valor'."""
        mod = _load_module(_TARGET_PATH)
        data = {"nome": "Joao", "total": 42}
        result = mod.generate_report(data)
        assert "nome: Joao" in result
        assert "total: 42" in result
