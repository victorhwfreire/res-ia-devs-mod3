# exercicios/aula-3/legacy/payment_gateway.py
#
# Gateway de pagamento — componente da codebase legada para mapeamento.
#
# NOTA: bug real será plantado pelo bug-smith.

class PaymentGateway:
    """Processa cobranças. Dependência do OrderProcessor."""

    def __init__(self, api_endpoint, timeout_seconds=30):
        self.endpoint = api_endpoint
        self.timeout = timeout_seconds

    def charge(self, customer_id, amount, currency="BRL"):
        # TODO: stub — bug-smith pode plantar bug de tratamento de erro aqui
        pass

    def refund(self, transaction_id, amount):
        # TODO: stub
        pass

    def get_transaction_status(self, transaction_id):
        # TODO: stub
        pass
