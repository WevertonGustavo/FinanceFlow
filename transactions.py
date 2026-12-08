
import sqlite3
from decimal import Decimal, InvalidOperation
from database import salvar_transacao, consultar_transacoes, atualizar_transacao, excluir_transacao



def registrar_transacao(tipo):
    print(f"\n--- Registrar {tipo} ---")

    descricao = input("Descrição: ").strip()

    if not descricao:
        print("A descrição não pode ficar vazia.")
        return

    if len(descricao) > 100:
        print("A descrição deve ter no máximo 100 caracteres.")
        return

    if not any(letra.isalnum() for letra in descricao):
        print("A descrição deve conter letras ou números.")
        return

    if tipo == "receita":
        categorias = [
            "Salário",
            "Freelance",
            "Investimentos",
            "Vendas",
            "Outros"
        ]
    else:
        categorias = [
            "Alimentação",
            "Transporte",
            "Moradia",
            "Saúde",
            "Lazer",
            "Educação",
            "Outros"
        ]

    print("\nCategorias disponíveis:")

    for indice, categoria in enumerate(categorias, start=1):
        print(f"{indice} - {categoria}")

    try:
        escolha = int(input("Escolha uma categoria: "))

        if escolha < 1 or escolha > len(categorias):
            print("Categoria inválida.")
            return

        categoria = categorias[escolha - 1]

    except ValueError:
        print("Digite um número válido.")
        return

    try:
        entrada_valor = input("Valor (R$): ").strip()

        if not entrada_valor:
            print("O valor não pode ficar vazio.")
            return

        valor = Decimal(entrada_valor.replace(",", "."))

        if not valor.is_finite() or valor <= 0:
            print("Informe um valor válido e maior que zero.")
            return

        if valor * 100 != (valor * 100).to_integral_value():
            print("Informe no máximo duas casas decimais.")
            return

        valor_centavos = int(valor * 100)

    except InvalidOperation:
        print("Valor inválido. Tente novamente.")
        return

    try:
        resultado = salvar_transacao(
            descricao,
            valor_centavos,
            tipo,
            categoria
        )

        if resultado:
            print(f"{tipo.capitalize()} registrada com sucesso!")

    except sqlite3.Error:
        print(
            "Não foi possível registrar a transação "
            "devido a um erro no banco de dados."
        )





def editar_transacao():
    print("\n========== EDITAR TRANSAÇÃO ==========")

    try:
        transacoes = consultar_transacoes()

    except sqlite3.Error:
        print(
            "Não foi possível acessar as transações "
            "devido a um erro no banco de dados."
        )
        return

    if not transacoes:
        print("Nenhuma transação cadastrada.")
        return

    for id_transacao, descricao, valor, tipo, data, categoria in transacoes:
        print(f"\nID: {id_transacao}")
        print(f"Descrição: {descricao}")
        print(f"Tipo: {tipo.capitalize()}")
        print(f"Categoria: {categoria}")
        print(f"Valor: R$ {valor / 100:.2f}")

    try:
        id_escolhido = int(
            input("\nDigite o ID da transação que deseja editar: ")
        )
    except ValueError:
        print("Digite um ID válido.")
        return

    transacao = next(
        (item for item in transacoes if item[0] == id_escolhido),
        None
    )

    if transacao is None:
        print("Transação não encontrada.")
        return

    _, descricao_atual, valor_atual, tipo, _, categoria_atual = transacao

    print("\nPressione Enter para manter os dados atuais.")

    nova_descricao = input(
        f"Nova descrição [{descricao_atual}]: "
    ).strip()

    if not nova_descricao:
        nova_descricao = descricao_atual

    if len(nova_descricao) > 100:
        print("A descrição deve ter no máximo 100 caracteres.")
        return

    if not any(letra.isalnum() for letra in nova_descricao):
        print("A descrição deve conter letras ou números.")
        return

    categorias = (
        ["Salário", "Freelance", "Investimentos", "Vendas", "Outros"]
        if tipo == "receita"
        else ["Alimentação", "Transporte", "Moradia", "Saúde",
              "Lazer", "Educação", "Outros"]
    )

    print("\nCategorias disponíveis:")

    for indice, categoria in enumerate(categorias, start=1):
        print(f"{indice} - {categoria}")

    print(f"Categoria atual: {categoria_atual}")

    escolha = input("Nova categoria (Enter para manter): ").strip()

    if escolha:
        try:
            indice = int(escolha)

            if indice < 1 or indice > len(categorias):
                print("Categoria inválida.")
                return

            nova_categoria = categorias[indice - 1]

        except ValueError:
            print("Digite um número válido.")
            return
    else:
        nova_categoria = categoria_atual

    try:
        entrada_valor = input(
            f"Novo valor (R$) [{valor_atual / 100:.2f}]: "
        ).strip()

        if entrada_valor:
            novo_valor = Decimal(entrada_valor.replace(",", "."))

            if not novo_valor.is_finite() or novo_valor <= 0:
                print("Informe um valor válido e maior que zero.")
                return

            if novo_valor * 100 != (novo_valor * 100).to_integral_value():
                print("Informe no máximo duas casas decimais.")
                return

            novo_valor_centavos = int(novo_valor * 100)

        else:
            novo_valor_centavos = valor_atual

    except InvalidOperation:
        print("Valor inválido.")
        return

    confirmar = input(
        "\nDeseja salvar as alterações? (s/n): "
    ).strip().lower()

    if confirmar != "s":
        print("Edição cancelada.")
        return

    try:
        resultado = atualizar_transacao(
            id_escolhido,
            nova_descricao,
            novo_valor_centavos,
            nova_categoria
        )

        if resultado:
            print("Transação atualizada com sucesso!")
        else:
            print("Não foi possível encontrar essa transação.")

    except sqlite3.Error:
        print(
            "Não foi possível atualizar a transação "
            "devido a um erro no banco de dados."
        )





def remover_transacao():
    print("\n========== EXCLUIR TRANSAÇÃO ==========")

    try:
        transacoes = consultar_transacoes()

    except sqlite3.Error:
        print(
            "Não foi possível acessar as transações "
            "devido a um erro no banco de dados."
        )
        return

    if not transacoes:
        print("Nenhuma transação cadastrada.")
        return

    for id_transacao, descricao, valor, tipo, data, categoria in transacoes:
        print(f"\nID: {id_transacao}")
        print(f"Descrição: {descricao}")
        print(f"Tipo: {tipo.capitalize()}")
        print(f"Categoria: {categoria}")
        print(f"Valor: R$ {valor / 100:.2f}")
        print(f"Data: {data}")

    try:
        id_escolhido = int(
            input("\nDigite o ID da transação que deseja excluir: ")
        )
    except ValueError:
        print("Digite um ID válido.")
        return

    transacao = next(
        (item for item in transacoes if item[0] == id_escolhido),
        None
    )

    if transacao is None:
        print("Transação não encontrada.")
        return

    print("\nTransação selecionada:")
    print(f"Descrição: {transacao[1]}")
    print(f"Valor: R$ {transacao[2] / 100:.2f}")
    print(f"Tipo: {transacao[3].capitalize()}")

    confirmar = input(
        "\nTem certeza que deseja excluir esta transação? (s/n): "
    ).strip().lower()

    if confirmar != "s":
        print("Exclusão cancelada.")
        return

    try:
        resultado = excluir_transacao(id_escolhido)

        if resultado:
            print("Transação excluída com sucesso!")
        else:
            print("Não foi possível encontrar essa transação.")

    except sqlite3.Error:
        print(
            "Não foi possível excluir a transação "
            "devido a um erro no banco de dados."
        )



