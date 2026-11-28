from arquivo import carregar_livros
from crud import (
    listar_acervo, 
    pesquisar_livros, 
    buscar_codigo, 
    cadastrar_livros, 
    registrar_venda, 
    editar_livro,
    excluir_livro,
    relatorios)

# Carrega o acervo de livros ao iniciar o programa
carregar_livros()

# Função para exibir o menu principal do sistema
def menu_principal():
    """Exibe o menu principal e retorna a opção escolhida."""
    print("\nSEBO\n")
    print("1 - Cadastrar livro")
    print("2 - Listar acervo")
    print("3 - Buscar livro")
    print("4 - Editar livro")
    print("5 - Registrar venda")
    print("6 - Excluir livro")
    print("7 - Relatórios")
    print("8 - Sair")

    opcao = input("\nEscolha uma opção: ").strip()
    print()
    return opcao

while True:
    opcao = menu_principal()
    if opcao == "1":
        cadastrar_livros()
    elif opcao == "2":
        print("Livros cadastrados")
        listar_acervo()
    elif opcao == "3":
        print("1. Pesquisar pelo título")
        print("2. Pesquisar pelo código")

        tipo_busca = input("Escolha uma opção: ").strip()
        
        if tipo_busca == "1":
            pesquisar_livros()
        
        elif tipo_busca == "2":
            buscar_codigo()
        
        else:
            print("Opção inválida")
        
    elif opcao == "4":
        editar_livro()
    elif opcao == "5":
        registrar_venda()
    elif opcao == "6":
        excluir_livro()
    elif opcao == "7":
        relatorios()
    elif opcao == "8":
        print("Obrigado por usar o Sistema Sebo Encontro dos Rios!...")
        break
    else:
        print("opção inválida...")