# test-bug-007-aula3-order-processor.py
#
# Testes de caracterizacao/repro para BUG-007 (Aula 3 — debugging de sistema legado).
#
# BUG-007 tem dois sub-defeitos no OrderProcessor:
#   (a) _calculate_total usa items[1:] — o primeiro item e omitido do total (off-by-one de slice).
#   (b) _validate_inventory retorna True (constante truthy) quando items e None/vazio,
#       fazendo pedidos sem itens passarem pela validacao de estoque.
#       Efeito colateral: como True e passado a _calculate_total, que chama True[1:],
#       o processo levanta TypeError em vez de retornar False.
#
# Categoria: Testes de caracterizacao (fotografam comportamento atual)
# Topico spec: "Testes de caracterizacao: fotografam o comportamento atual antes de mexer"
#              "Workflow /debug: reproduz, isola e diagnostica um bug"
#              "Agente como investigador autonomo de sistemas desconhecidos/legados"
#
# Comando de repro (versao buggy):
#   cd out/IH-261/repo-alunos
#   python -m pytest main/testes/test-bug-007-aula3-order-processor.py -v
#
# Resultado esperado no main (buggy): FALHA (total incorreto, validacao bypassada)
# Resultado esperado no gabarito:     PASSA
#
# Para testar o gabarito:
#   GABARITO=1 python -m pytest main/testes/test-bug-007-aula3-order-processor.py -v

import os
import importlib.util
import pytest


def _load_order_processor(path):
    spec = importlib.util.spec_from_file_location("order_processor", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_BASE          = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_GABARITO_PATH = os.path.join(_BASE, "gabaritos", "exercicios", "aula-3", "legacy", "order_processor.py")
_MAIN_PATH     = os.path.join(_BASE, "main", "exercicios", "aula-3", "legacy", "order_processor.py")
_USE_GABARITO  = os.environ.get("GABARITO", "0") == "1"
_TARGET_PATH   = _GABARITO_PATH if _USE_GABARITO else _MAIN_PATH


# ── Stubs / mocks inline ──────────────────────────────────────────────────────

class _FakeDB:
    def __init__(self, orders):
        self._orders = orders

    def get(self, key):
        return self._orders.get(key)


class _FakeInventory:
    def check_availability(self, product_id, quantity):
        return True  # sempre disponivel nos testes

    def reserve(self, product_id, quantity):
        pass


class _FakePayment:
    def __init__(self, always_approve=True):
        self._approve = always_approve
        self.last_charged = None

    def charge(self, customer_id, amount):
        self.last_charged = amount
        return self._approve


class _FakeNotifier:
    def notify_order_confirmed(self, email, order_id):
        pass


def _make_processor(orders, always_approve=True):
    mod = _load_order_processor(_TARGET_PATH)
    db       = _FakeDB(orders)
    inv      = _FakeInventory()
    payment  = _FakePayment(always_approve)
    notifier = _FakeNotifier()
    return mod.OrderProcessor(db, inv, payment, notifier), payment


# ── BUG-007(a): off-by-one em _calculate_total ────────────────────────────────

class TestBug007aCalculateTotal:
    """
    BUG-007(a) — _calculate_total deve somar TODOS os itens do pedido.
    A versao buggy usa items[1:] e omite o primeiro item.

    FALHA no main: total de pedido com 2 itens nao inclui o primeiro.
    PASSA no gabarito: total correto inclui todos os itens.
    """

    def _order_with_two_items(self):
        return {
            "order:ORD-1": {
                "order_id": "ORD-1",
                "customer_id": "CUST-1",
                "customer_email": "cliente@exemplo.com",
                "items": [
                    {"product_id": "PROD-A", "quantity": 1, "price": 50.0},
                    {"product_id": "PROD-B", "quantity": 2, "price": 30.0},
                ],
            }
        }

    def test_total_includes_first_item(self):
        """
        Pedido com 2 itens: PROD-A (1x R$50) + PROD-B (2x R$30) = R$110.
        Versao buggy: total = 2*30 = R$60 (omite PROD-A).
        """
        orders = self._order_with_two_items()
        proc, payment = _make_processor(orders)

        order = orders["order:ORD-1"]
        items = order["items"]
        total = proc._calculate_total(order, items)

        assert total == pytest.approx(110.0), (
            f"BUG-007(a): total calculado = {total}, esperado = 110.0. "
            "O primeiro item (PROD-A, R$50) foi omitido — items[1:] em vez de items."
        )

    def test_total_single_item_order(self):
        """
        Pedido com 1 item: PROD-A (3x R$20) = R$60.
        Versao buggy: total = 0.0 (items[1:] de lista com 1 elemento e vazia).
        """
        orders = {
            "order:ORD-2": {
                "order_id": "ORD-2",
                "customer_id": "CUST-2",
                "customer_email": "outro@exemplo.com",
                "items": [
                    {"product_id": "PROD-A", "quantity": 3, "price": 20.0},
                ],
            }
        }
        proc, payment = _make_processor(orders)
        order = orders["order:ORD-2"]
        items = order["items"]
        total = proc._calculate_total(order, items)

        assert total == pytest.approx(60.0), (
            f"BUG-007(a): total calculado = {total}, esperado = 60.0. "
            "Pedido de 1 item retornou 0.0 — items[1:] de lista unitaria e vazia."
        )

    def test_process_charges_correct_total(self):
        """
        Verifica que o gateway de pagamento recebe o total correto (R$110).
        Na versao buggy, recebe R$60 — o cliente nao e cobrado pelo primeiro item.
        """
        orders = self._order_with_two_items()
        proc, payment = _make_processor(orders)
        proc.process("ORD-1")

        assert payment.last_charged == pytest.approx(110.0), (
            f"BUG-007(a): gateway cobrou {payment.last_charged}, esperado 110.0. "
            "O cliente nao foi cobrado pelo primeiro item do pedido."
        )


# ── BUG-007(b): _validate_inventory retorna True para items vazio/None ────────

class TestBug007bValidateInventory:
    """
    BUG-007(b) — _validate_inventory deve retornar None (nao True) quando o pedido
    nao tem itens. A versao buggy retorna True, deixando pedidos sem itens prosseguirem.

    Efeito colateral do bug na versao buggy: _calculate_total recebe True (nao uma lista),
    tenta True[1:] e levanta TypeError. process() nao retorna False graciosamente — falha
    com excecao nao tratada. Ambos os comportamentos sao incorretos e devem ser detectados.

    FALHA no main: _validate_inventory retorna True (truthy nao-lista) para items=[].
    PASSA no gabarito: _validate_inventory retorna None para items=[].
    """

    def _make_bare_processor(self):
        mod = _load_order_processor(_TARGET_PATH)
        inv      = _FakeInventory()
        payment  = _FakePayment()
        notifier = _FakeNotifier()
        return mod.OrderProcessor({}, inv, payment, notifier)

    def test_validate_inventory_rejects_empty_items(self):
        """items=[] deve fazer _validate_inventory retornar valor falsy."""
        proc = self._make_bare_processor()
        order_empty = {"items": []}
        result = proc._validate_inventory(order_empty)

        assert not result, (
            f"BUG-007(b): _validate_inventory retornou {result!r} para items=[] — "
            "deveria retornar None/falsy para pedido sem itens. "
            "Bug: 'if not items: return True' em vez de 'return None'."
        )

    def test_validate_inventory_rejects_none_items(self):
        """items=None deve fazer _validate_inventory retornar valor falsy."""
        proc = self._make_bare_processor()
        order_none = {"items": None}
        result = proc._validate_inventory(order_none)

        assert not result, (
            f"BUG-007(b): _validate_inventory retornou {result!r} para items=None — "
            "deveria retornar None/falsy para pedido sem itens."
        )

    def test_validate_inventory_returns_list_for_valid_items(self):
        """
        Para items nao-vazio com estoque disponivel, _validate_inventory deve
        retornar a lista de itens (nao True nem None).
        """
        proc = self._make_bare_processor()
        items = [{"product_id": "PROD-A", "quantity": 1}]
        order = {"items": items}
        result = proc._validate_inventory(order)

        assert isinstance(result, list), (
            f"BUG-007(b): _validate_inventory retornou {type(result).__name__!r} "
            "para pedido valido — esperado list."
        )

    def test_process_rejects_order_without_items_cleanly(self):
        """
        process() deve retornar False quando o pedido nao tem itens — sem lancar excecao.
        Na versao buggy, _validate_inventory retorna True, e _calculate_total tenta
        True[1:], levantando TypeError. Ambos (TypeError e retorno nao-False) sao falhas.
        """
        orders = {
            "order:ORD-EMPTY": {
                "order_id": "ORD-EMPTY",
                "customer_id": "CUST-1",
                "customer_email": "cliente@exemplo.com",
                "items": [],
            }
        }
        proc, payment = _make_processor(orders)

        try:
            result = proc.process("ORD-EMPTY")
        except (TypeError, AttributeError) as exc:
            pytest.fail(
                f"BUG-007(b): process() levantou {type(exc).__name__} para pedido sem itens: {exc}. "
                "Causa raiz: _validate_inventory retornou True (nao None), e "
                "_calculate_total tentou True[1:]. process() deve retornar False graciosamente."
            )

        assert result is False, (
            f"BUG-007(b): process() retornou {result!r} para pedido sem itens — "
            "deveria retornar False."
        )
