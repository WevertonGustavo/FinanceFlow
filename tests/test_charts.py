import unittest
import sqlite3
from io import StringIO
from unittest.mock import patch
from contextlib import redirect_stdout

import charts


class TestCharts(unittest.TestCase):

    def test_formatar_moeda(self):
        resultado = charts.formatar_moeda(300000)

        self.assertEqual(resultado, "R$ 3.000,00")

    @patch("charts.calcular_totais")
    def test_exibir_grafico_financeiro(self, mock_calcular):
        mock_calcular.return_value = (300000, 100000)

        saida = StringIO()

        with redirect_stdout(saida):
            charts.exibir_grafico_financeiro()

        resultado = saida.getvalue()

        self.assertIn("Receitas", resultado)
        self.assertIn("Despesas", resultado)
        self.assertIn("Saldo", resultado)
        self.assertIn("R$ 3.000,00", resultado)
        self.assertIn("R$ 1.000,00", resultado)
        self.assertIn("R$ 2.000,00", resultado)

    @patch("charts.calcular_totais")
    def test_tratar_erro_no_grafico(self, mock_calcular):
        mock_calcular.side_effect = sqlite3.Error

        saida = StringIO()

        with redirect_stdout(saida):
            charts.exibir_grafico_financeiro()

        resultado = saida.getvalue()

        self.assertIn(
            "Não foi possível gerar o gráfico financeiro.",
            resultado
        )


if __name__ == "__main__":
    unittest.main()