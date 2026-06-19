from database import conectar


# EXIBIR LIVROS
def exibir_livro(livro):
    print(f"ID: {livro[0]}")
    print(f"Título: {livro[1]}")
    print(f"Autor: {livro[2]}")
    print(f"Gênero: {livro[3]}")
    print(f"Ano: {livro[4]}")
    print(f"Quantidade: {livro[5]}")
    print("-" * 30)


# CADASTRAR LIVRO 
def cadastrar_livro():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return

    cursor = conexao.cursor()

    titulo = input("Título: ")
    autor = input("Autor: ")
    genero = input("Gênero: ")
    ano = int(input("Ano: "))
    quantidade = int(input("Quantidade: "))

    sql = """
    INSERT INTO livros (titulo, autor, genero, ano, quantidade)
    VALUES (%s, %s, %s, %s, %s)
    """

    valores = (titulo, autor, genero, ano, quantidade)

    cursor.execute(sql, valores)

    conexao.commit()

    print("Livro cadastrado com sucesso!")

    cursor.close()
    conexao.close()


# LISTAR LIVRO
def listar_livros():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return
    
    cursor = conexao.cursor()

    sql = """
    SELECT id, titulo, autor, genero, ano, quantidade
    FROM livros
    """

    cursor.execute(sql)

    livros = cursor.fetchall()

    if livros:
        for livro in livros:
            exibir_livro(livro)
    else:
        print("Nenhum livro cadastrado.")

    cursor.close()
    conexao.close()


# BUSCAR LIVROS POR ID
def buscar_livro_por_id():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return
    
    cursor = conexao.cursor()

    id_livro = int(input("Digite o id do livro: "))

    sql = """
    SELECT id, titulo, autor, genero, ano, quantidade
    FROM livros
    WHERE id = %s
    """

    valores = (id_livro,)

    cursor.execute(sql, valores)

    livro = cursor.fetchone()

    if livro:
        exibir_livro(livro)
    else:
        print("Livro não encontrado.")

    cursor.close()
    conexao.close()

