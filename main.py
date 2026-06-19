from utils import limpar_tela, pausar
from livros import menu_livros
from usuarios import menu_usuarios


def menu_principal():
    opcao = ""

    while opcao != "0":
        limpar_tela()
        print("\n===== SMARTLIBRARY =====")
        print("1 - Livros")
        print("2 - Usuários")
        print("3 - Empréstimos")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            limpar_tela()
            menu_livros()
        elif opcao == "2":
            limpar_tela()
            menu_usuarios()
        elif opcao == "3":
            limpar_tela()
            print("Módulo de empréstimos ainda não implementado.")
            pausar()
        elif opcao == "0":
            print("Saindo do sistema...")
        else:
            print("Opção inválida.")
            pausar()

menu_principal()