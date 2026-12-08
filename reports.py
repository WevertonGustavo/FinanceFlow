from database import (
    consultar_transacoes,
    calcular_totais,
    filtrar_transacoes,
    filtrar_transacoes_por_periodo
)
import sqlite3
from datetime import datetime


def formatar_dinheiro(valor_centavos):
    valor = valor_centavos / 100
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def consultar_saldo():
    try:
        receitas, despesas = calcular_totais()

    except sqlite3.Error:
        print(
            "Não foi possível consultar o saldo "
            "devido a um erro no banco de dados."
        )
        return

    saldo = receitas - despesas

    print("\n========== RESUMO FINANCEIRO ==========")
    print(f"Total de receitas: {formatar_dinheiro(receitas)}")
    print(f"Total de despesas: {formatar_dinheiro(despesas)}")
    print("---------------------------------------")
    print(f"Saldo atual:       {formatar_dinheiro(saldo)}")
    print("=======================================")


def listar_transacoes():
    try:
        transacoes = consultar_transacoes()

    except sqlite3.Error:
        print(
            "Não foi possível carregar o histórico "
            "devido a um erro no banco de dados."
        )
        return

    print("\n========== HISTÓRICO FINANCEIRO ==========")

    if not transacoes:
        print("Nenhuma transação cadastrada.")
        return

    for id_transacao, descricao, valor, tipo, data, categoria in transacoes:
        print(f"\nID: {id_transacao}")
        print(f"Descrição: {descricao}")
        print(f"Categoria: {categoria}")
        print(f"Tipo: {tipo.capitalize()}")
        print(f"Valor: {formatar_dinheiro(valor)}")
        print(f"Data: {data}")

    print("\n==========================================")


def pesquisar_transacoes():
    print("\n========== PESQUISAR TRANSAÇÕES ==========")
    print("1 - Todas as transações")
    print("2 - Somente receitas")
    print("3 - Somente despesas")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tipo = None
    elif opcao == "2":
        tipo = "receita"
    elif opcao == "3":
        tipo = "despesa"
    else:
        print("Opção inválida.")
        return

    categoria = input(
        "Digite uma categoria ou pressione Enter para ignorar: "
    ).strip()

    if not categoria:
        categoria = None

    try:
        transacoes = filtrar_transacoes(tipo, categoria)

    except sqlite3.Error:
        print(
            "Não foi possível realizar a pesquisa "
            "devido a um erro no banco de dados."
        )
        return

    print("\n========== RESULTADO DA PESQUISA ==========")

    if not transacoes:
        print("Nenhuma transação encontrada.")
        return

    for id_transacao, descricao, valor, tipo, data, categoria in transacoes:
        print(f"\nID: {id_transacao}")
        print(f"Descrição: {descricao}")
        print(f"Categoria: {categoria}")
        print(f"Tipo: {tipo.capitalize()}")
        print(f"Valor: {formatar_dinheiro(valor)}")
        print(f"Data: {data}")

    print("\n===========================================")


def pesquisar_por_periodo():
    print("\n========== PESQUISA POR PERÍODO ==========")

    data_inicial = input("Data inicial (AAAA-MM-DD): ").strip()
    data_final = input("Data final (AAAA-MM-DD): ").strip()

    try:
        inicio = datetime.strptime(data_inicial, "%Y-%m-%d")
        fim = datetime.strptime(data_final, "%Y-%m-%d")

        if inicio > fim:
            print("A data inicial não pode ser posterior à data final.")
            return

    except ValueError:
        print("Data inválida. Utilize o formato AAAA-MM-DD.")
        return

    try:
        transacoes = filtrar_transacoes_por_periodo(
            data_inicial,
            data_final
        )

    except sqlite3.Error:
        print(
            "Não foi possível pesquisar o período "
            "devido a um erro no banco de dados."
        )
        return

    print("\n========== RESULTADO DA PESQUISA ==========")

    if not transacoes:
        print("Nenhuma transação encontrada nesse período.")
        return

    for id_transacao, descricao, valor, tipo, data, categoria in transacoes:
        print(f"\nID: {id_transacao}")
        print(f"Descrição: {descricao}")
        print(f"Categoria: {categoria}")
        print(f"Tipo: {tipo.capitalize()}")
        print(f"Valor: {formatar_dinheiro(valor)}")
        print(f"Data: {data}")

    print("\n===========================================")


