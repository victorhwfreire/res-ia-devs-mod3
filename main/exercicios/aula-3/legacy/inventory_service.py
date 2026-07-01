# exercicios/aula-3/legacy/inventory_service.py
#
# Serviço de inventário — componente da codebase legada para mapeamento.
# O system-mapper deve identificar este módulo e suas dependências em system-map.md.
#
# NOTA: bug real será plantado pelo bug-smith.

class InventoryService:
    """Gerencia o estoque de produtos. Dependência do OrderProcessor."""

    def __init__(self, db_connection):
        self.db = db_connection
        self._cache = {}

    def check_availability(self, product_id, quantity):
        # TODO: stub — bug-smith pode plantar bug de concorrência aqui
        pass

    def reserve(self, product_id, quantity):
        # TODO: stub
        pass

    def release(self, product_id, quantity):
        # TODO: stub
        pass

    def get_stock_level(self, product_id):
        # TODO: stub
        pass
