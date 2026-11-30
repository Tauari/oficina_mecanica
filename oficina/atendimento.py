from datetime import datetime

from estruturas.fila import Fila


class Espera:
    def __init__(self, placa, cliente, queixa):
        self.placa = placa
        self.cliente = cliente
        self.queixa = queixa
        self.chegada = datetime.now()


class Atendimento:
    def __init__(self, boxes):
        self.livres = boxes
        self.guincho = Fila()
        self.normal = Fila()

    def chegar(self, placa, cliente, queixa, guincho=False):
        espera = Espera(placa, cliente, queixa)
        if guincho:
            self.guincho.enfileirar(espera)
        else:
            self.normal.enfileirar(espera)
        return espera

    def chamar(self):
        if self.livres == 0:
            return None
        if not self.guincho.vazia():
            espera = self.guincho.desenfileirar()
        else:
            espera = self.normal.desenfileirar()
        if espera:
            self.livres -= 1
        return espera

    def liberar_box(self):
        self.livres += 1
        return self.chamar()
