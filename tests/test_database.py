
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

import database


class TestDatabase(unittest.TestCase):


    def test_atualizar_transacao(self):
        database.salvar_transacao(
            "Compra",
            5000,
            "despesa",
            "Alimentação"
        )

        transacoes = database.consultar_transacoes()
        id_transacao = transacoes[0][0]

        resultado = database.atualizar_transacao(
            id_transacao,
            "Supermercado",
            8000,
            "Alimentação"
        )

        transacoes_atualizadas = database.consultar_transacoes()

        self.assertEqual(resultado, 1)
        self.assertEqual(
            transacoes_atualizadas[0][1],
            "Supermercado"
        )
        self.assertEqual(
            transacoes_atualizadas[0][2],
            8000
        )


    def test_filtrar_transacoes_por_tipo(self):
        database.salvar_transacao(
            "Salário",
            300000,
            "receita",
            "Salário"
        )

        database.salvar_transacao(
            "Aluguel",
            100000,
            "despesa",
            "Moradia"
        )

        transacoes = database.filtrar_transacoes(tipo="receita")

        self.assertEqual(len(transacoes), 1)
        self.assertEqual(transacoes[0][1], "Salário")

    def test_filtrar_transacoes_por_categoria(self):
        database.salvar_transacao(
            "Mercado",
            15000,
            "despesa",
            "Alimentação"
        )

        database.salvar_transacao(
            "Ônibus",
            5000,
            "despesa",
            "Transporte"
        )

        transacoes = database.filtrar_transacoes(
            categoria="Alimentação"
        )

        self.assertEqual(len(transacoes), 1)
        self.assertEqual(transacoes[0][5], "Alimentação")


    def test_filtrar_transacoes_por_periodo(self):
        database.salvar_transacao(
            "Salário",
            300000,
            "receita",
            "Salário"
        )

        transacoes = database.consultar_transacoes()
        data_registro = transacoes[0][4][:10]

        resultado = database.filtrar_transacoes_por_periodo(
            data_registro,
            data_registro
        )

        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0][1], "Salário")

    def test_integridade_do_banco(self):
        with database.conexao_segura() as conexao:
            cursor = conexao.cursor()
            cursor.execute("PRAGMA integrity_check")

            resultado = cursor.fetchone()[0]

        self.assertEqual(resultado, "ok")



    def test_bloquear_valor_zero(self):
        with self.assertRaises(database.sqlite3.IntegrityError):
            database.salvar_transacao(
                "Teste inválido",
                0,
                "despesa",
                "Outros"
            )


    def setUp(self):
        self.diretorio_temporario = tempfile.TemporaryDirectory()

        self.caminho_banco = (
            Path(self.diretorio_temporario.name) / "teste.db"
        )

        self.patch_banco = patch.object(
            database,
            "CAMINHO_BANCO",
            self.caminho_banco
        )

        self.patch_banco.start()

        database.criar_tabela()

    def tearDown(self):
        self.patch_banco.stop()
        self.diretorio_temporario.cleanup()

    
    def test_salvar_e_consultar_transacao(self):
        database.salvar_transacao(
            "Salário",
            250000,
            "receita",
            "Salário"
        )

        transacoes = database.consultar_transacoes()

        self.assertEqual(len(transacoes), 1)
        self.assertEqual(transacoes[0][1], "Salário")
        self.assertEqual(transacoes[0][2], 250000)

    def test_calcular_totais(self):
        database.salvar_transacao(
            "Salário",
            300000,
            "receita",
            "Salário"
        )

        database.salvar_transacao(
            "Aluguel",
            100000,
            "despesa",
            "Moradia"
        )

        receitas, despesas = database.calcular_totais()

        self.assertEqual(receitas, 300000)
        self.assertEqual(despesas, 100000)

    def test_excluir_transacao(self):
        database.salvar_transacao(
            "Compra",
            5000,
            "despesa",
            "Alimentação"
        )

        transacoes = database.consultar_transacoes()
        id_transacao = transacoes[0][0]

        resultado = database.excluir_transacao(id_transacao)

        self.assertEqual(resultado, 1)
        self.assertEqual(database.consultar_transacoes(), [])

        

    def test_consultar_resumo_mensal(self):
        database.salvar_transacao(
            "Salário",
            300000,
            "receita",
            "Salário"
        )

        database.salvar_transacao(
            "Aluguel",
            100000,
            "despesa",
            "Moradia"
        )

        resumos = database.consultar_resumo_mensal()

        self.assertEqual(len(resumos), 1)
        self.assertEqual(resumos[0][1], 300000)
        self.assertEqual(resumos[0][2], 100000)

    def test_consultar_despesas_por_categoria(self):
        database.salvar_transacao(
            "Mercado",
            15000,
            "despesa",
            "Alimentação"
        )

        database.salvar_transacao(
            "Restaurante",
            10000,
            "despesa",
            "Alimentação"
        )

        database.salvar_transacao(
            "Ônibus",
            5000,
            "despesa",
            "Transporte"
        )

        despesas = database.consultar_despesas_por_categoria()

        self.assertEqual(len(despesas), 2)
        self.assertEqual(despesas[0], ("Alimentação", 25000))
        self.assertEqual(despesas[1], ("Transporte", 5000))


if __name__ == "__main__":
    unittest.main()
