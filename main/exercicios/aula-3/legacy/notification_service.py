# exercicios/aula-3/legacy/notification_service.py
#
# Serviço de notificação — componente da codebase legada para mapeamento.
#
# NOTA: bug real será plantado pelo bug-smith.

class NotificationService:
    """Envia notificações ao cliente (email, SMS). Dependência do OrderProcessor."""

    def __init__(self, smtp_config, sms_provider):
        self.smtp = smtp_config
        self.sms = sms_provider

    def notify_order_confirmed(self, customer_email, order_id):
        # TODO: stub — bug-smith pode plantar bug de template aqui
        pass

    def notify_payment_failed(self, customer_email, order_id, reason):
        # TODO: stub
        pass

    def notify_shipment(self, customer_email, order_id, tracking_code):
        # TODO: stub
        pass
