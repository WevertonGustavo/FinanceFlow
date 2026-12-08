import csv
from datetime import datetime
from pathlib import Path

from database import consultar_transacoes
from formatting import formatar_valor_csv


def exportar_transacoes_csv():
    try:
        transacoes = consultar_transacoes()

        if not transacoes:
            print("\nNão existem transações para exportar.")
            return

        pasta_exports = Path(__file__).resolve().parent / "exports"
        pasta_exports.mkdir(exist_ok=True)

        nome_arquivo = (
            f"financeflow_{datetime.now():%Y%m%d_%H%M%S_%f}.csv"
        )

        caminho_arquivo = pasta_exports / nome_arquivo

        with open(
            caminho_arquivo,
            mode="w",
            newline="",
            encoding="utf-8-sig"
        ) as arquivo:

            escritor = csv.writer(arquivo, delimiter=";")

            escritor.writerow([
                "ID",
                "Descrição",
                "Valor (R$)",
                "Tipo",
                "Data",
                "Categoria"
            ])

            for (
                id_transacao,
                descricao,
                valor_centavos,
                tipo,
                data,
                categoria
            ) in transacoes:

                escritor.writerow([
                    id_transacao,
                    descricao,
                    formatar_valor_csv(valor_centavos),
                    tipo,
                    data,
                    categoria
                ])

        print("\nExportação realizada com sucesso!")
        print(f"Arquivo salvo em: {caminho_arquivo}")

    except (OSError, csv.Error) as erro:
        print(f"\nErro ao exportar transações: {erro}")

    except Exception as erro:
        print(f"\nNão foi possível acessar as transações: {erro}")
