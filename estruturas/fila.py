from estruturas.lista import No


class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def enfileirar(self, dado):
        no = No(dado)
        if self.fim:
            self.fim.proximo = no
        else:
            self.inicio = no
        self.fim = no

    def desenfileirar(self):
        if self.vazia():
            return None
        dado = self.inicio.dado
        self.inicio = self.inicio.proximo
        if self.inicio is None:
            self.fim = None
        return dado

    def primeiro(self):
        if self.vazia():
            return None
        return self.inicio.dado

    def vazia(self):
        return self.inicio is None

    def __iter__(self):
        atual = self.inicio
        while atual:
            yield atual.dado
            atual = atual.proximo
