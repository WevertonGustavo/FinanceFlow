
import csv
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

import export


class TestExportacao(unittest.TestCase):

    def setUp(self):
        self.diretorio_temporario = tempfile.TemporaryDirectory()

        self.caminho_export = (
            Path(self.diretorio_temporario.name) / "export.py"
        )

        self.patch_arquivo = patch.object(
            export,
            "__file__",
            str(self.caminho_export)
        )

        self.patch_arquivo.start()

    def tearDown(self):
        self.patch_arquivo.stop()
        self.diretorio_temporario.cleanup()

    def test_exportar_transacoes_csv(self):
        transacoes = [
            (
                1,
                "Salário",
                250000,
                "receita",
                "2026-12-08 10:00:00",
                "Salário"
            )
        ]

        with patch.object(
            export,
            "consultar_transacoes",
            return_value=transacoes
        ):
            export.exportar_transacoes_csv()

        pasta_exports = (
            Path(self.diretorio_temporario.name) / "exports"
        )

        arquivos = list(pasta_exports.glob("*.csv"))

        self.assertEqual(len(arquivos), 1)

        with open(
            arquivos[0],
            mode="r",
            encoding="utf-8-sig",
            newline=""
        ) as arquivo:

            leitor = csv.reader(arquivo, delimiter=";")
            linhas = list(leitor)

        self.assertEqual(linhas[0][0], "ID")
        self.assertEqual(linhas[1][1], "Salário")
        self.assertEqual(linhas[1][2], "2500,00")

    def test_nao_exportar_sem_transacoes(self):
        with patch.object(
            export,
            "consultar_transacoes",
            return_value=[]
        ):
            export.exportar_transacoes_csv()

        pasta_exports = (
            Path(self.diretorio_temporario.name) / "exports"
        )

        self.assertFalse(pasta_exports.exists())


if __name__ == "__main__":
    unittest.main()
