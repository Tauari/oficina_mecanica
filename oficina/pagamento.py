from datetime import datetime

from estruturas.lista import Lista


class Pagamento:
    def __init__(self, pagador, os, forma, parcelas, valor_pecas, valor_mao_de_obra):
        self.pagador = pagador
        self.os = os
        self.forma = forma
        self.parcelas = parcelas
        self.valor_pecas = valor_pecas
        self.valor_mao_de_obra = valor_mao_de_obra
        self.total = valor_pecas + valor_mao_de_obra
        self.data = datetime.now()


class Consumo:
    def __init__(self, cliente, placa, os, produto, lote, quantidade):
        self.cliente = cliente
        self.placa = placa
        self.os = os
        self.produto = produto
        self.lote = lote
        self.quantidade = quantidade
        self.valor = quantidade * lote.preco_venda


class Caixa:
    def __init__(self, estoque, ordens):
        self.estoque = estoque
        self.ordens = ordens
        self.pagamentos = Lista()
        self.consumos = Lista()

    def fechar(self, numero, pagador, forma, parcelas, hoje):
        os = self.ordens.buscar(numero)
        if os is None or not os.remontado:
            return None
        if forma not in ("PIX", "Cartão", "Dinheiro"):
            return None
        if forma != "Cartão":
            parcelas = 1
        if parcelas < 1:
            return None

        self.estoque.descartar_vencidos(hoje)
        for peca in os.pecas:
            if self.estoque.buscar_produto(peca.codigo).quantidade() < peca.quantidade:
                return None

        valor_pecas = 0
        for peca in os.pecas:
            produto = self.estoque.buscar_produto(peca.codigo)
            for lote, quantidade in self.estoque.baixar(peca.codigo, peca.quantidade, hoje):
                consumo = Consumo(os.cliente, os.placa, numero, produto, lote, quantidade)
                self.consumos.adicionar(consumo)
                valor_pecas += consumo.valor

        valor_mao_de_obra = 0
        for servico in os.servicos:
            valor_mao_de_obra += servico.valor

        pagamento = Pagamento(pagador, numero, forma, parcelas, valor_pecas, valor_mao_de_obra)
        self.pagamentos.adicionar(pagamento)
        self.ordens.abertas.remover(lambda os: os.numero == numero)
        return pagamento
