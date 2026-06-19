from database import conectar


# EXIBIR USUARIO
def exibir_usuario(usuario):
    print(f"ID: {usuario[0]}")
    print(f"Nome: {usuario[1]}")
    print(f"Email: {usuario[2]}")
    print(f"Data de Cadastro: {usuario[3]}")
    print("-" * 30)


# CADASTRAR USUARIO 
def cadastrar_usuario():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return

    cursor = conexao.cursor()

    nome = input("Nome: ")
    email = input("Email: ")

    sql = """
    INSERT INTO usuarios (nome, email)
    VALUES (%s, %s)
    """

    valores = (nome, email)

    cursor.execute(sql, valores)

    conexao.commit()

    print("Usuário cadastrado com sucesso!")

    cursor.close()
    conexao.close()


# LISTAR USUÁRIOS
def listar_usuarios():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return
    
    cursor = conexao.cursor()

    sql = """
    SELECT id, nome, email, data_cadastro
    FROM usuarios
    """

    cursor.execute(sql)

    usuarios = cursor.fetchall()

    if usuarios:
        for usuario in usuarios:
            exibir_usuario(usuario)
    else:
        print("Nenhum usuário cadastrado.")

    cursor.close()
    conexao.close()


# BUSCAR USUARIOS POR ID
def buscar_usuario_por_id():
    conexao = conectar()

    if conexao is None:
        print("Não foi possível conectar ao banco.")
        return
    
    cursor = conexao.cursor()

    id_usuario = int(input("Digite o id do usuario: "))

    sql = """
    SELECT id, nome, email, data_cadastro
    FROM usuarios
    WHERE id = %s
    """

    valores = (id_usuario,)

    cursor.execute(sql, valores)

    usuario = cursor.fetchone()

    if usuario:
        exibir_usuario(usuario)
    else:
        print("Usuário não encontrado.")

    cursor.close()
    conexao.close()
