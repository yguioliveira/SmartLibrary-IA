from utils import limpar_tela, pausar
from database import conectar


def registrar_emprestimo():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return

    cursor = conexao.cursor()

    id_usuario = int(input("Digite o seu id: "))
    id_livro = int(input("Digite o id do livro: "))

    sql_usuario = """
    SELECT id, nome, email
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

    sql = """
    SELECT id, titulo, autor, genero, ano, quantidade
    FROM livros
    WHERE id = %s
    """

    valores = (id_livro,)

    cursor.execute(sql, valores)

    livro = cursor.fetchone()

    if livro:
        quantidade = livro[5]

        if quantidade > 0:
            print("Livro disponível para empréstimo.")

            confirmar = input("Confirmar empréstimo? (s/n): ")

            if confirmar.lower() == "s":

                sql_emprestimo = """
                INSERT INTO emprestimos (id_usuario, id_livro)
                VALUES (%s, %s)
                """

                valores_emprestimo = (id_usuario, id_livro)

                cursor.execute(sql_emprestimo, valores_emprestimo)

                sql_atualizar_livro = """
                UPDATE livros
                SET quantidade = quantidade - 1
                WHERE id = %s
                """

                valores_livro = (id_livro,)

                cursor.execute(sql_atualizar_livro, valores_livro)

                conexao.commit()
                print("Empréstimo realizado com sucesso!")
            else:
                print("Empréstimo cancelado.")
        else:
            print("Livro sem quantidade disponível.")
    else:
        print("Livro não encontrado.")

    cursor.close()
    conexao.close()


def listar_emprestimos():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return

    cursor = conexao.cursor()

    sql = """
    SELECT 
        emprestimos.id,
        usuarios.nome,
        livros.titulo,
        emprestimos.data_emprestimo,
        emprestimos.data_devolucao,
        emprestimos.status
    FROM emprestimos
    INNER JOIN usuarios ON emprestimos.id_usuario = usuarios.id
    INNER JOIN livros ON emprestimos.id_livro = livros.id
    """

    cursor.execute(sql)

    emprestimos = cursor.fetchall()

    if emprestimos:
        for emprestimo in emprestimos:
            print(f"ID: {emprestimo[0]}")
            print(f"Usuário: {emprestimo[1]}")
            print(f"Livro: {emprestimo[2]}")
            print(f"Data do empréstimo: {emprestimo[3]}")
            print(f"Data de devolução: {emprestimo[4]}")
            print(f"Status: {emprestimo[5]}")
            print("-" * 30)
    else:
        print("Nenhum empréstimo cadastrado.")

    cursor.close()
    conexao.close()


def devolver_livro():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return

    cursor = conexao.cursor()

    id_emprestimo = int(input("Digite o id do empréstimo: "))

    sql = """
    SELECT id, id_livro, status
    FROM emprestimos
    WHERE id = %s
    """

    valores = (id_emprestimo,)

    cursor.execute(sql, valores)

    emprestimo = cursor.fetchone()

    if emprestimo is None:
        print("Empréstimo não encontrado.")
        cursor.close()
        conexao.close()
        return

    id_livro = emprestimo[1]
    status = emprestimo[2]

    if status == "devolvido":
        print("Este empréstimo já foi devolvido.")
        cursor.close()
        conexao.close()
        return

    confirmar = input("Confirmar devolução? (s/n): ")

    if confirmar.lower() == "s":
        sql_devolucao = """
        UPDATE emprestimos
        SET status = 'devolvido',
            data_devolucao = CURRENT_TIMESTAMP
        WHERE id = %s
        """

        valores_devolucao = (id_emprestimo,)

        cursor.execute(sql_devolucao, valores_devolucao)

        sql_atualizar_livro = """
        UPDATE livros
        SET quantidade = quantidade + 1
        WHERE id = %s
        """

        valores_livro = (id_livro,)

        cursor.execute(sql_atualizar_livro, valores_livro)

        conexao.commit()

        print("Livro devolvido com sucesso!")
    else:
        print("Devolução cancelada.")

    cursor.close()
    conexao.close()


def menu_emprestimos():
    opcao = ""

    while opcao != "0":
        limpar_tela()
        print("\n===== MENU EMPRÉSTIMOS =====")
        print("1 - Registrar empréstimo")
        print("2 - Listar empréstimos")
        print("3 - Devolver livro")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            limpar_tela()
            registrar_emprestimo()
            pausar()
        elif opcao == "2":
            limpar_tela()
            listar_emprestimos()
            pausar()
        elif opcao == "3":
            limpar_tela()
            devolver_livro()
            pausar()
        elif opcao == "0":
            print("Voltando ao menu principal...")
        else:
            print("Opção inválida.")
            pausar()
