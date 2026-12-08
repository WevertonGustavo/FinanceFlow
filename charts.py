
import sqlite3

from database import calcular_totais
from formatting import formatar_valor_centavos

def formatar_moeda(valor_centavos):
    return f"R$ {formatar_valor_centavos(valor_centavos)}"


def exibir_grafico_financeiro():
    print("\n========== GRÁFICO FINANCEIRO ==========")

    try:
        receitas, despesas = calcular_totais()

    except sqlite3.Error:
        print("Não foi possível gerar o gráfico financeiro.")
        return

    saldo = receitas - despesas

    valores = [
        ("Receitas", receitas),
        ("Despesas", despesas),
        ("Saldo", saldo)
    ]

    maior_valor = max(abs(valor) for _, valor in valores)

    tamanho_maximo = 30

    for nome, valor in valores:
        if maior_valor == 0:
            tamanho_barra = 0
        else:
            tamanho_barra = int(
                abs(valor) / maior_valor * tamanho_maximo
            )

        barra = "█" * tamanho_barra

        print(
            f"\n{nome:<10} | "
            f"{barra:<30} "
            f"R$ {formatar_valor_centavos(valor)}"
        )

    print("\n========================================")
