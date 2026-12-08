import sqlite3

from database import calcular_totais

def formatar_moeda(valor_centavos):
    valor = valor_centavos / 100

    formatado = f"{valor:,.2f}"
    formatado = formatado.replace(",", "X")
    formatado = formatado.replace(".", ",")
    formatado = formatado.replace("X", ".")

    return f"R$ {formatado}"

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
            f"{formatar_moeda(valor)}"
        )

    print("\n========================================")