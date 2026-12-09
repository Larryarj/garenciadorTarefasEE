class no_tarefa:

    """Representa um nó da lista duplamente encadeada contendo os dados de uma tarefa."""

    def __init__(self, tarefa_id: int, titulo: str, prioridade: str = "Média"): #O(1)
        self.id = tarefa_id
        self.titulo = titulo
        self.prioridade = prioridade
        self.concluida = False
        self.anterior = None
        self.proximo = None

    def __str__(self):
        status = "Concluída" if self.concluida else "Pendente"
        return f"[#{self.id}] {self.titulo} | Prioridade: {self.prioridade} | Status: {status}"
