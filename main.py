
from database import criar_tabela

from reports import (
    consultar_saldo,
    listar_transacoes,
    pesquisar_transacoes,
    pesquisar_por_periodo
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
    print("9 - Sair")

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
            print("Obrigado por utilizar o FinanceFlow!")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
