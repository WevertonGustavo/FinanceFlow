
from charts import exibir_grafico_financeiro
from export import exportar_transacoes_csv
from database import criar_tabela

from reports import (
    consultar_saldo,
    listar_transacoes,
    pesquisar_transacoes,
    pesquisar_por_periodo,
    exibir_resumo_mensal,
    exibir_despesas_por_categoria
)


from transactions import (
    registrar_transacao,
    editar_transacao,
    remover_transacao
)


def exibir_menu():
    print("\n" + "=" * 35)
    print("           FINANCEFLOW")
    print("=" * 35)

    print("1 - Registrar receita")
    print("2 - Registrar despesa")
    print("3 - Consultar saldo")
    print("4 - Listar transações")
    print("5 - Editar transação")
    print("6 - Excluir transação")
    print("7 - Pesquisar transações")
    print("8 - Pesquisar por período")
    print("9 - Exportar transações para CSV")
    print("10 - Exibir resumo mensal")
    print("11 - Despesas por categoria")
    print("12 - Gráfico financeiro")
    print("13 - Sair")
    

    print("=" * 35)


def main():
    criar_tabela()
    

    while True:
        exibir_menu()

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            registrar_transacao("receita")

        elif opcao == "2":
            registrar_transacao("despesa")

        elif opcao == "3":
            consultar_saldo()

        elif opcao == "4":
            listar_transacoes()

        elif opcao == "5":
            editar_transacao()

        elif opcao == "6":
            remover_transacao()

        elif opcao == "7":
            pesquisar_transacoes()

        elif opcao == "8":
            pesquisar_por_periodo()

        elif opcao == "9":
            exportar_transacoes_csv()

        elif opcao == "10":
            exibir_resumo_mensal()

        elif opcao == "11":
            exibir_despesas_por_categoria()

        elif opcao == "12":
            exibir_grafico_financeiro()

        elif opcao == "13":
            print("Obrigado por utilizar o FinanceFlow!")
            break

        else:
            print("Opção inválida. Tente novamente.")



if __name__ == "__main__":
    main()
