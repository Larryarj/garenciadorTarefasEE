from src.gerenciador import gerenciadorTarefas


def exibir_menu():
    print("\n=== GERENCIADOR DE TAREFAS (LISTA DUPLAMENTE ENCADEADA) ===")
    print("1. Adicionar tarefa")
    print("2. Remover tarefa")
    print("3. Buscar tarefa por ID")
    print("4. Listar todas as tarefas")
    print("5. Marcar tarefa como concluída")
    print("6. Alterar prioridade da tarefa")
    print("0. Sair")


def ler_inteiro(mensagem: str):
    while True:
        try:
            return int(input(mensagem).strip())
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def main():
    gerenciador = gerenciadorTarefas()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            titulo = input("Título da tarefa: ")
            prioridade = input("Prioridade (Baixa/Média/Alta): ")
            print(gerenciador.adicionar_tarefa(titulo, prioridade))

        elif opcao == "2":
            tarefa_id = ler_inteiro("ID da tarefa para remover: ")
            print(gerenciador.remover_tarefa(tarefa_id))

        elif opcao == "3":
            tarefa_id = ler_inteiro("ID da tarefa para buscar: ")
            print(gerenciador.buscaTarefa(tarefa_id))

        elif opcao == "4":
            print("\n--- LISTA DE TAREFAS ---")
            print(gerenciador.listartarefas())

        elif opcao == "5":
            tarefa_id = ler_inteiro("ID da tarefa concluída: ")
            print(gerenciador.concluirTarefa(tarefa_id))

        elif opcao == "6":
            tarefa_id = ler_inteiro("ID da tarefa para alterar a prioridade: ")
            nova_prioridade = input("Nova prioridade (Baixa/Média/Alta): ")
            print(gerenciador.alterarPrioridade(tarefa_id, nova_prioridade))

        elif opcao == "0":
            print("Encerrando o sistema.")
            break

        else:
            print("Opção inválida. Tente novamente.")

main()
