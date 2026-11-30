from estruturas.lista import Lista


class NoArvore:
    def __init__(self, dado):
        self.dado = dado
        self.filhos = Lista()

    def adicionar_filho(self, dado):
        filho = NoArvore(dado)
        self.filhos.adicionar(filho)
        return filho

    def exibir(self, nivel=0):
        print("    " * nivel + str(self.dado))
        for filho in self.filhos:
            filho.exibir(nivel + 1)

    def buscar(self, condicao):
        if condicao(self.dado):
            return self.dado
        for filho in self.filhos:
            achado = filho.buscar(condicao)
            if achado is not None:
                return achado
        return None
