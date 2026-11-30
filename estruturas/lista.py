class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class Lista:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def adicionar(self, dado):
        no = No(dado)
        if self.fim:
            self.fim.proximo = no
        else:
            self.inicio = no
        self.fim = no

    def buscar(self, condicao):
        for dado in self:
            if condicao(dado):
                return dado
        return None

    def remover(self, condicao):
        anterior = None
        atual = self.inicio
        while atual:
            if condicao(atual.dado):
                if anterior:
                    anterior.proximo = atual.proximo
                else:
                    self.inicio = atual.proximo
                if atual is self.fim:
                    self.fim = anterior
                return atual.dado
            anterior = atual
            atual = atual.proximo
        return None

    def __iter__(self):
        atual = self.inicio
        while atual:
            yield atual.dado
            atual = atual.proximo
