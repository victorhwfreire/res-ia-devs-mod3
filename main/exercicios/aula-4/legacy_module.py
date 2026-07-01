# exercicios/aula-4/legacy_module.py
#
# Modulo candidato a refatoracao — alta complexidade ciclomatica e gargalos de performance.
# O aluno executa o ciclo: characterization tests -> refatoracao -> testes verdes -> benchmark.


class ReportGenerator:
    """
    Gerador de relatorios — modulo de alta complexidade.
    Candidato a refatoracao na Aula 4.
    """

    def generate_monthly_report(self, start_date, end_date, filters=None,
                                 include_summary=True, include_details=True,
                                 include_charts=False, export_format="json",
                                 user_role="analyst"):
        """
        Gera relatorio mensal.
        """
        try:
            transactions = self._fetch_transactions(start_date, end_date)
        except Exception:
            transactions = []

        if filters:
            transactions = self._apply_filters(transactions, filters)

        result = {}
        if include_summary:
            result["summary"] = self._calculate_summary(transactions)
        if include_details:
            result["details"] = transactions
        if include_charts:
            result["charts"] = []

        return self._format_output(result, export_format)

    def _fetch_transactions(self, start_date, end_date):
        """
        Busca transacoes no periodo. Levanta excecao em caso de erro.
        Stub: retorna lista vazia para periodo sem dados.
        """
        if start_date > end_date:
            raise ValueError(f"start_date ({start_date}) > end_date ({end_date})")
        return []

    def _apply_filters(self, transactions, filters):
        """
        Aplica filtros sobre a lista de transacoes.
        """
        if not filters:
            return transactions

        result = []
        for txn in transactions:
            match = True
            for key, values in filters.items():
                if isinstance(values, list):
                    allowed = set(values)  # pre-computado dentro do loop interno
                else:
                    allowed = {values}
                if txn.get(key) not in allowed:
                    match = False
                    break
            if match:
                result.append(txn)
        return result

    def _calculate_summary(self, transactions):
        """Calcula resumo: total de transacoes e soma dos valores."""
        total_amount = sum(t.get("amount", 0) for t in transactions)
        return {"count": len(transactions), "total_amount": total_amount}

    def _format_output(self, data, export_format):
        """Formata o resultado no formato solicitado."""
        if export_format == "json":
            return data
        elif export_format == "csv":
            return str(data)
        else:
            raise ValueError(f"Formato nao suportado: {export_format}")
