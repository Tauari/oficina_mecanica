from datetime import datetime

from oficina.diagnostico import criar_arvore
from estruturas.lista import Lista


class Peca:
    def __init__(self, codigo, quantidade):
        self.codigo = codigo
        self.quantidade = quantidade


class Servico:
    def __init__(self, nome, valor):
        self.nome = nome
        self.valor = valor


class OrdemServico:
    def __init__(self, numero, placa, cliente, mecanico):
        self.numero = numero
        self.placa = placa
        self.cliente = cliente
        self.mecanico = mecanico
        self.abertura = datetime.now()
        self.diagnostico = criar_arvore()
        self.pecas = Lista()
        self.servicos = Lista()
        self.remontado = False


class OrdensServico:
    def __init__(self, estoque):
        self.estoque = estoque
        self.abertas = Lista()
        self.ultimo_numero = 0

    def abrir(self, espera, mecanico):
        self.ultimo_numero += 1
        os = OrdemServico(self.ultimo_numero, espera.placa, espera.cliente, mecanico)
        self.abertas.adicionar(os)
        return os

    def buscar(self, numero):
        return self.abertas.buscar(lambda os: os.numero == numero)

    def adicionar_peca(self, numero, codigo, quantidade):
        os = self.buscar(numero)
        produto = self.estoque.buscar_produto(codigo)
        if os is None or produto is None or quantidade <= 0:
            return None
        peca = os.pecas.buscar(lambda peca: peca.codigo == codigo)
        total = quantidade
        if peca:
            total += peca.quantidade
        if produto.quantidade() < total:
            return None
        if peca:
            peca.quantidade = total
        else:
            peca = Peca(codigo, quantidade)
            os.pecas.adicionar(peca)
        return peca

    def remover_peca(self, numero, codigo):
        os = self.buscar(numero)
        if os is None:
            return None
        return os.pecas.remover(lambda peca: peca.codigo == codigo)

    def adicionar_servico(self, numero, nome, valor):
        os = self.buscar(numero)
        if os is None:
            return None
        servico = Servico(nome, valor)
        os.servicos.adicionar(servico)
        return servico

    def remover_servico(self, numero, nome):
        os = self.buscar(numero)
        if os is None:
            return None
        return os.servicos.remover(lambda servico: servico.nome == nome)

    def concluir_remontagem(self, numero):
        os = self.buscar(numero)
        if os:
            os.remontado = True
        return os
