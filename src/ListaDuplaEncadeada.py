from src.no_tarefa import no_tarefa

class ListaDuplamenteEncadeada:
    # Estrutura de dados central implementada manualmente com ponteiros duplos

    def __init__(self): # O(1)
        self.head = None #1
        self.tail = None #1
        self.tamanho = 0 #1

    def inserir_no_fim(self, novo_no): #O(1)

        if self.head == None: # 1
            self.head = novo_no  # 1
            self.tail = novo_no # 1
            self.tamanho += 1 # 1

        else:
            novo_no.anterior = self.tail #1
            self.tail.proximo = novo_no #1
            self.tail = novo_no #1
            self.tamanho += 1 #1
            return True #1 

    def busca(self, id_tarefa: int):  #O (n/2)
        if self.head == None: #1
            return None #1

        if self.head.id == id_tarefa: #1
            return self.head #1

        elif self.tail.id == id_tarefa: #1
            return self.tail #1

        auxhead = self.head.proximo #1
        auxtail = self.tail.anterior #1
        while auxhead != None and auxtail != None: # O(n/2)
            if auxhead.id == id_tarefa: #1
                return auxhead #1
            if auxtail.id == id_tarefa: #1
                return auxtail #1

            if auxhead == auxtail or auxhead.proximo == auxtail: #1
                return None #1

            auxhead = auxhead.proximo #1
            auxtail = auxtail.anterior #1

        return None #1

    def remover_por_id(self, id_tarefa: int): # O(n/2)
        if self.head == None: #1
            return None #1

        # Caso 1: único elemento na lista
        if self.head == self.tail and self.head.id == id_tarefa: #1
            removido = self.head #1
            self.head = None #1
            self.tail = None #1
            self.tamanho -= 1 #1
            return removido #1

        # Caso 2: remover pela cabeça (head)
        if self.head.id == id_tarefa: #1
            removido = self.head #1
            self.head = self.head.proximo #1
            self.head.anterior = None #1
            removido.proximo = None #1
            self.tamanho -= 1 #1
            return removido #1

        # Caso 3: remover pela cauda (tail)
        if self.tail.id == id_tarefa: #1
            removido = self.tail #1
            self.tail = self.tail.anterior #1
            self.tail.proximo = None #1
            removido.anterior = None #1
            self.tamanho -= 1 #1
            return removido #1

        # Caso 4: buscar e remover no meio
        alvo = self.busca(id_tarefa) # n/2
        if alvo == None: #1
            return None #1

        alvo.anterior.proximo = alvo.proximo #1
        alvo.proximo.anterior = alvo.anterior #1
        alvo.anterior = None #1
        alvo.proximo = None #1
        self.tamanho -= 1 #1
        return alvo #1

    # def listar_todos(self): #O(n)

    #     if self.head == None: #1
    #         return None #1

    #     elementos = ["None"] #1
    #     aux = self.head #1
    #     while aux != None: # O(n)
    #         if aux.concluida == False: #1
    #             tupla = str((aux.id,aux.titulo)) #1
    #             elementos.append(tupla) #1
    #         aux = aux.proximo #1
    #     elementos.append("None") #1
    #     return (" <- -> ".join(elementos)) #1


    def listar_todos(self): #O(n)

        if self.head == None: #1
            return None #1

        elementos = [] #1
        aux = self.head #1
        while aux != None: # O(n)
            aux = aux.proximo #1
        return elementos


    def mover_para_cima(self, tarefa_id: int): #O(n/2)
        # Verifica se a lista está vazia
        if self.head == None: #1
            return False, "A lista está vazia." #1

        # Procura a tarefa pelo ID
        aux = self.busca(tarefa_id) # n/2
        if aux == None: #1
            return False, "Tarefa não encontrada." #1

        # Se já for o primeiro elemento, não há como subir
        if aux.anterior == None:
            return False, "A tarefa já está no início da lista." #1

        anterior = aux.anterior #1
        antes_do_anterior = anterior.anterior #1
        depois_do_atual = aux.proximo #1

        # Atualiza o nó que vinha antes do 'anterior' (ou o head)
        if antes_do_anterior != None: #1
            antes_do_anterior.proximo = aux #1
        else:
            self.head = aux #1

        # Atualiza o nó que vinha depois de 'aux' (ou o tail)
        if depois_do_atual != None: #1
            depois_do_atual.anterior = anterior #1
        else:
            self.tail = anterior #1

        # Troca os ponteiros entre 'anterior' e 'aux'
        aux.anterior = antes_do_anterior #1
        aux.proximo = anterior #1
        anterior.anterior = aux #1
        anterior.proximo = depois_do_atual #1

        return True, f"Tarefa #{tarefa_id} movida uma posição para cima." #1
    