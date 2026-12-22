import sqlite3

NOME_BANCO = "exercicios.db"


def conectar():
    # Abre a conexão com o arquivo do banco. Se o arquivo não existir, o SQLite cria.
    conexao = sqlite3.connect(NOME_BANCO)
    # Faz cada linha vir como um dicionário, mais fácil de devolver na API
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela():
    # Cria a tabela de exercícios, só se ela ainda não existir
    conexao = conectar()
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS exercicios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            grupo TEXT NOT NULL,
            nota INTEGER NOT NULL
        )
        """
    )
    conexao.commit()
    conexao.close()


def buscar_por_grupo(grupo):
    # Devolve os exercícios do grupo, do melhor pro pior
    conexao = conectar()
    linhas = conexao.execute(
        "SELECT nome, grupo, nota FROM exercicios WHERE grupo = ? ORDER BY nota DESC",
        (grupo.lower(),),
    ).fetchall()
    conexao.close()
    return [dict(linha) for linha in linhas]


def adicionar_exercicio(nome, grupo, nota):
    # Salva um exercício novo no banco
    conexao = conectar()
    conexao.execute(
        "INSERT INTO exercicios (nome, grupo, nota) VALUES (?, ?, ?)",
        (nome, grupo.lower(), nota),
    )
    conexao.commit()
    conexao.close()

def apagar_exercicio(nome, grupo):
    # Apaga os exercícios com esse nome exato e esse grupo. Devolve quantos foram apagados.
    conexao = conectar()
    cursor = conexao.execute(
        "DELETE FROM exercicios WHERE nome = ? AND grupo = ?",
        (nome, grupo.lower()),
    )
    conexao.commit()
    apagados = cursor.rowcount
    conexao.close()
    return apagados
