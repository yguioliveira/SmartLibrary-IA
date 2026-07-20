from utils import limpar_tela, pausar
from database import conectar


def exibir_recomendacao(livro):
    print(f"ID: {livro[0]}")
    print(f"Título: {livro[1]}")
    print(f"Autor: {livro[2]}")
    print(f"Gênero: {livro[3]}")
    print(f"Ano: {livro[4]}")
    print(f"Quantidade: {livro[5]}")
    print("-" * 30)


def recomendar_por_usuario():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return

    cursor = conexao.cursor()

    id_usuario = int(input("Digite o id do usuário: "))

    sql_usuario = """
    SELECT id, nome
    FROM usuarios
    WHERE id = %s
    """

    valores_usuario = (id_usuario,)

    cursor.execute(sql_usuario, valores_usuario)

    usuario = cursor.fetchone()

    if usuario is None:
        print("Usuário não encontrado.")
        cursor.close()
        conexao.close()
        return

    sql_recomendacoes = """
    SELECT DISTINCT livros.id, livros.titulo, livros.autor, livros.genero, livros.ano, livros.quantidade
    FROM livros
    WHERE livros.quantidade > 0
    AND livros.genero IN (
        SELECT livros.genero
        FROM emprestimos
        INNER JOIN livros ON emprestimos.id_livro = livros.id
        WHERE emprestimos.id_usuario = %s
    )
    AND livros.id NOT IN (
        SELECT id_livro
        FROM emprestimos
        WHERE id_usuario = %s
    )
    """

    valores_recomendacoes = (id_usuario, id_usuario)

    cursor.execute(sql_recomendacoes, valores_recomendacoes)

    recomendacoes = cursor.fetchall()

    print(f"\nRecomendações para {usuario[1]}:")

    if recomendacoes:
        for livro in recomendacoes:
            exibir_recomendacao(livro)
    else:
        print("Nenhuma recomendação encontrada para este usuário.")

    cursor.close()
    conexao.close()


def listar_livros_disponiveis():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return

    cursor = conexao.cursor()

    sql = """
    SELECT id, titulo, autor, genero, ano, quantidade
    FROM livros
    WHERE quantidade > 0
    """

    cursor.execute(sql)

    livros = cursor.fetchall()

    if livros:
        for livro in livros:
            exibir_recomendacao(livro)
    else:
        print("Nenhum livro disponível no momento.")

    cursor.close()
    conexao.close()


def menu_recomendacoes():
    opcao = ""

    while opcao != "0":
        limpar_tela()
        print("\n===== MENU RECOMENDAÇÕES =====")
        print("1 - Recomendar livros por usuário")
        print("2 - Listar livros disponíveis")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            limpar_tela()
            recomendar_por_usuario()
            pausar()
        elif opcao == "2":
            limpar_tela()
            listar_livros_disponiveis()
            pausar()
        elif opcao == "0":
            print("Voltando ao menu principal...")
        else:
            print("Opção inválida.")
            pausar()
