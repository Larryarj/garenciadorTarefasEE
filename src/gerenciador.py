from src.ListaDuplaEncadeada import ListaDuplamenteEncadeada
from src.no_tarefa import no_tarefa

class gerenciadorTarefas:
    
    def __init__(self):
            self.lista = ListaDuplamenteEncadeada()
            self.proximo_id = 1

    def adicionar_tarefa(self,  titulo: str, prioridade: str):
        nova_tarefa = no_tarefa(self.proximo_id, titulo, prioridade) 
        self.lista.inserir_no_fim(nova_tarefa)
        self.proximo_id += 1
        return f"Tarefa adicionada: {titulo}"

    def listartarefas(self):
        tarefas = self.lista.listar_todos()
        if tarefas != None:
            return tarefas
        else:
            return "Lista vazia"

    def remover_tarefa(self, id: int):
        removido = self.lista.remover_por_id(id)
        if removido == None:
            return "Lista vazia"
        else:
            return f"Tarefa removida: {removido.titulo}"

    def buscaTarefa(self, id):
        tarefa =  self.lista.busca(id)
        if tarefa != None:
            return tarefa
        else:
            return "tarefa não encotrada."

    def concluirTarefa(self, id):
        tarefa = self.lista.busca(id)
        if tarefa == None:
            return "tarefa não encontrada."
        tarefa.concluida = True
        return f"Tarefa #{tarefa.id ,tarefa.titulo} marcada como concluída."

    def alterarPrioridade(self, id, nova_proridade):
        sucesso, mensagem = self.lista.alterar_prioridade(id,nova_proridade)
        if sucesso:
            return (mensagem)
        else:
            return (mensagem)
    