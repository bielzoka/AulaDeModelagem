NOME_ARQUIVO = "tarefas.txt"

print("---Gerenciador de Tarefas 1.0---")

while True:
    print("\nMenu")
    print("1. Adicionar Tarefa")
    print("2. Listar Tarefas")
    print("3. Sair")

    opcao = input("escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite uma nova tarefa:  ")
        with open(NOME_ARQUIVO,"a", encoding="utf-8") as arquivo:
            arquivo.write(tarefa + "\n")

    elif opcao == "2":
        print("\n---Suas Tarefas---")
        try:
            with open (NOME_ARQUIVO, "r", encoding="utf-8") as arquivo:
                tarefas = arquivo.readlines()

                if not tarefas:
                    print("Lista Vazia")
                else:
                    for i, linha in enumerate(tarefas, 1):
                        print(f"{i}. {linha.strip()}")

        except FileExistsError:
            print("Nenhuma Tarefa Encontrada(arquivo ainda não existe).")

    elif opcao == "3":
        print("Saindo...Falouuuu!")
        break
    else:
        print("Opção inválida! Tente novamente.")