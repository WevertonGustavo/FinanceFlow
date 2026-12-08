
import sqlite3
from contextlib import contextmanager
from pathlib import Path


CAMINHO_BANCO = Path(__file__).resolve().parent / "financeflow.db"
def tratar_erro_banco(erro):
    print(f"\nErro ao acessar o banco de dados: {erro}")


def conectar():
    return sqlite3.connect(CAMINHO_BANCO)

@contextmanager
def conexao_segura():
    conexao = conectar()

    try:
        yield conexao
    except sqlite3.Error:
        conexao.rollback()
        raise
    finally:
        conexao.close()





def criar_tabela():
    try:
        with conexao_segura() as conexao:
            cursor = conexao.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS transacoes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    descricao TEXT NOT NULL,
                    valor_centavos INTEGER NOT NULL CHECK(valor_centavos > 0),
                    tipo TEXT NOT NULL CHECK(tipo IN ('receita', 'despesa')),
                    data_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    categoria TEXT NOT NULL DEFAULT 'Outros'
                )
            """)

            cursor.execute("PRAGMA table_info(transacoes)")
            colunas = [coluna[1] for coluna in cursor.fetchall()]

            if "categoria" not in colunas:
                cursor.execute("""
                    ALTER TABLE transacoes
                    ADD COLUMN categoria TEXT NOT NULL DEFAULT 'Outros'
                """)

            cursor.execute("""
                SELECT sql
                FROM sqlite_master
                WHERE type = 'table' AND name = 'transacoes'
            """)

            estrutura = cursor.fetchone()[0]
            estrutura_normalizada = "".join(estrutura.split()).lower()

            if "check(valor_centavos>0)" not in estrutura_normalizada:

                cursor.execute("""
                    SELECT COUNT(*)
                    FROM transacoes
                    WHERE valor_centavos <= 0
                """)

                valores_invalidos = cursor.fetchone()[0]

                if valores_invalidos > 0:
                    print(
                        "Migração cancelada: existem transações "
                        "com valores inválidos no banco de dados."
                    )
                    return

                cursor.execute("DROP TABLE IF EXISTS transacoes_nova")

                cursor.execute("""
                    CREATE TABLE transacoes_nova (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        descricao TEXT NOT NULL,
                        valor_centavos INTEGER NOT NULL
                            CHECK(valor_centavos > 0),
                        tipo TEXT NOT NULL
                            CHECK(tipo IN ('receita', 'despesa')),
                        data_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        categoria TEXT NOT NULL DEFAULT 'Outros'
                    )
                """)

                cursor.execute("""
                    INSERT INTO transacoes_nova
                    (id, descricao, valor_centavos, tipo,
                     data_registro, categoria)
                    SELECT id, descricao, valor_centavos, tipo,
                           data_registro, categoria
                    FROM transacoes
                """)

                cursor.execute("DROP TABLE transacoes")

                cursor.execute("""
                    ALTER TABLE transacoes_nova
                    RENAME TO transacoes
                """)

            conexao.commit()

    except sqlite3.Error as erro:
        tratar_erro_banco(erro)
        raise






def salvar_transacao(descricao, valor_centavos, tipo, categoria):
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            INSERT INTO transacoes
            (descricao, valor_centavos, tipo, categoria)
            VALUES (?, ?, ?, ?)
        """, (descricao, valor_centavos, tipo, categoria))

        conexao.commit()

    return True




def consultar_transacoes():
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT id, descricao, valor_centavos, tipo,
                   data_registro, categoria
            FROM transacoes
            ORDER BY id DESC
        """)

        transacoes = cursor.fetchall()

    return transacoes





def calcular_totais():
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT
                COALESCE(SUM(CASE WHEN tipo = 'receita'
                    THEN valor_centavos ELSE 0 END), 0),
                COALESCE(SUM(CASE WHEN tipo = 'despesa'
                    THEN valor_centavos ELSE 0 END), 0)
            FROM transacoes
        """)

        receitas, despesas = cursor.fetchone()

    return receitas, despesas




def filtrar_transacoes(tipo=None, categoria=None):
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        consulta = """
            SELECT id, descricao, valor_centavos, tipo,
                   data_registro, categoria
            FROM transacoes
            WHERE 1=1
        """

        parametros = []

        if tipo:
            consulta += " AND tipo = ?"
            parametros.append(tipo)

        if categoria:
            consulta += " AND categoria = ?"
            parametros.append(categoria)

        consulta += " ORDER BY id DESC"

        cursor.execute(consulta, parametros)
        transacoes = cursor.fetchall()

    return transacoes




def filtrar_transacoes_por_periodo(data_inicial, data_final):
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT id, descricao, valor_centavos, tipo,
                   data_registro, categoria
            FROM transacoes
            WHERE date(data_registro) BETWEEN date(?) AND date(?)
            ORDER BY data_registro DESC
        """, (data_inicial, data_final))

        transacoes = cursor.fetchall()

    return transacoes




def atualizar_transacao(id_transacao, descricao, valor_centavos, categoria):
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            UPDATE transacoes
            SET descricao = ?,
                valor_centavos = ?,
                categoria = ?
            WHERE id = ?
        """, (descricao, valor_centavos, categoria, id_transacao))

        alteradas = cursor.rowcount
        conexao.commit()

    return alteradas




def excluir_transacao(id_transacao):
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            DELETE FROM transacoes
            WHERE id = ?
        """, (id_transacao,))

        excluidas = cursor.rowcount
        conexao.commit()

    return excluidas


def testar_integridade():
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        cursor.execute("PRAGMA integrity_check")
        resultado = cursor.fetchone()[0]

        print(f"\nIntegridade do banco: {resultado}")


def consultar_resumo_mensal():
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT
                strftime('%Y-%m', data_registro) AS mes,

                COALESCE(
                    SUM(CASE
                        WHEN tipo = 'receita'
                        THEN valor_centavos
                        ELSE 0
                    END), 0
                ),

                COALESCE(
                    SUM(CASE
                        WHEN tipo = 'despesa'
                        THEN valor_centavos
                        ELSE 0
                    END), 0
                )

            FROM transacoes

            GROUP BY strftime('%Y-%m', data_registro)

            ORDER BY mes DESC
        """)

        resumos = cursor.fetchall()

    return resumos


def consultar_despesas_por_categoria():
    with conexao_segura() as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT
                categoria,
                SUM(valor_centavos)
            FROM transacoes
            WHERE tipo = 'despesa'
            GROUP BY categoria
            ORDER BY SUM(valor_centavos) DESC
        """)

        despesas = cursor.fetchall()

    return despesas


