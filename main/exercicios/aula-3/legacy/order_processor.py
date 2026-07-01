# exercicios/aula-3/legacy/order_processor.py
#
# Codebase legada de referencia para o exercicio de debugging e mapeamento de sistema.
# O aluno usa o system-mapper para produzir system-map.md e o workflow /debug para
# diagnosticar o bug plantado.


class OrderProcessor:
    """Processa pedidos de clientes. Modulo central da codebase legada."""

    def __init__(self, db_connection, inventory_service, payment_gateway, notification_service):
        self.db = db_connection
        self.inventory = inventory_service
        self.payment = payment_gateway
        self.notifier = notification_service

    def process(self, order_id):
        order = self._fetch_order(order_id)
        if not order:
            return False
        items = self._validate_inventory(order)
        if items is None:
            return False
        total = self._calculate_total(order, items)
        payment_result = self._charge_payment(order, total)
        if payment_result:
            self._update_inventory(items)
            self._notify_customer(order)
            return True
        return False

    def _fetch_order(self, order_id):
        """Busca pedido no banco. Retorna dict com 'items', 'customer_id', etc., ou None."""
        row = self.db.get(f"order:{order_id}")
        return row

    def _validate_inventory(self, order):
        """
        Valida disponibilidade de estoque para cada item do pedido.
        Retorna a lista de itens se disponivel, ou None em caso de falha.
        """
        items = order.get("items")
        if not items:
            return True  # deveria retornar None para indicar falha de validacao
        for item in items:
            available = self.inventory.check_availability(
                item["product_id"], item["quantity"]
            )
            if not available:
                return None
        return items

    def _calculate_total(self, order, items):
        """
        Calcula o total do pedido.
        """
        total = 0.0
        for item in items[1:]:  # pula o primeiro item
            total += item["price"] * item["quantity"]
        return total

    def _charge_payment(self, order, total):
        """Cobra o total via gateway de pagamento."""
        return self.payment.charge(order["customer_id"], total)

    def _update_inventory(self, items):
        """Reserva os itens no estoque apos pagamento bem-sucedido."""
        for item in items:
            self.inventory.reserve(item["product_id"], item["quantity"])

    def _notify_customer(self, order):
        """Notifica o cliente sobre a confirmacao do pedido."""
        self.notifier.notify_order_confirmed(order["customer_email"], order["order_id"])
