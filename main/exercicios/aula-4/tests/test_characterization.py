# exercicios/aula-4/tests/test_characterization.py
#
# Testes de caracterização para o módulo de refatoração.
# DEVEM ser gerados e passando ANTES de qualquer mudança no legacy_module.py.
# Se algum teste falhar após a refatoração, o comportamento foi alterado — HITL obrigatório.

import pytest
# from legacy_module import ReportGenerator  # descomente ao configurar fixtures


class TestReportGeneratorCharacterization:
    """
    Testes de caracterizacao do ReportGenerator.
    Estes testes sao o guardrail da refatoracao — todos devem passar antes e apos.
    """

    def test_generate_monthly_report_returns_data(self):
        # TODO: o aluno preenche com Claude Code durante a Aula 4
        pytest.skip("stub — gerar com Claude Code antes de tocar no codigo")

    def test_generate_monthly_report_with_filters(self):
        pytest.skip("stub — gerar com Claude Code antes de tocar no codigo")

    def test_generate_monthly_report_empty_period(self):
        pytest.skip("stub — gerar com Claude Code antes de tocar no codigo")

    def test_apply_filters_preserves_all_matching(self):
        pytest.skip("stub — gerar com Claude Code antes de tocar no codigo")
