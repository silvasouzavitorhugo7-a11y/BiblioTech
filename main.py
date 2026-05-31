from login import login
from usuarios import *
from livros import *
from emprestimos import *

if login():
    while True:

        print("\n===== MENU =====")
        print("1 - Adicionar Usuario")
        print("2 - Adicionar Livro")
        print("3 - Cadastrar Emprestimo")
        print("4 - Remover Usuario")
        print("5 - Remover Livro")
        print("6 - Finalizar Emprestimo")
        print("7 - Listar Livros")
        print("8 - Listar Usuarios")
        print("9 - Listar Emprestimos")
        print("10 - Atualizar Usuario")
        print("11 - Atualizar Livro")
        print("12 - Atualizar Emprestimo")
        print("13 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_usuario()

        elif opcao == "2":
            adicionar_livro()

        elif opcao == "3":
            cadastrar_emprestimo()

        elif opcao == "4":
            remover_usuario()

        elif opcao == "5":
            remover_livro()

        elif opcao == "6":
            finalizar_emprestimo()

        elif opcao == "7":
            listar_livros()

        elif opcao == "8":
            listar_usuarios()

        elif opcao == "9":
            listar_emprestimos()

        elif opcao == "10":
            atualizar_usuario()

        elif opcao == "11":
            atualizar_livros()

        elif opcao == "12":
            atualizar_emprestimos()

        elif opcao == "13":
            print("Saindo do sistema...")
            break
