from estruturas.fila import Fila
from estruturas.lista import Lista


class Lote:
    def __init__(self, numero, fornecedor, preco_compra, preco_venda, data_compra, validade, quantidade):
        self.numero = numero
        self.fornecedor = fornecedor
        self.preco_compra = preco_compra
        self.preco_venda = preco_venda
        self.data_compra = data_compra
        self.validade = validade
        self.quantidade = quantidade


class Produto:
    def __init__(self, codigo, nome, minimo):
        self.codigo = codigo
        self.nome = nome
        self.minimo = minimo
        self.lotes = Fila()

    def quantidade(self):
        total = 0
        for lote in self.lotes:
            total += lote.quantidade
        return total


class Estoque:
    def __init__(self):
        self.produtos = Lista()
        self.perdas = Lista()

    def cadastrar_produto(self, codigo, nome, minimo):
        if self.buscar_produto(codigo):
            return None
        produto = Produto(codigo, nome, minimo)
        self.produtos.adicionar(produto)
        return produto

    def buscar_produto(self, codigo):
        return self.produtos.buscar(lambda produto: produto.codigo == codigo)

    def comprar(self, codigo, numero, fornecedor, preco_compra, preco_venda, data_compra, validade, quantidade):
        produto = self.buscar_produto(codigo)
        if produto is None:
            return None
        lote = Lote(numero, fornecedor, preco_compra, preco_venda, data_compra, validade, quantidade)
        produto.lotes.enfileirar(lote)
        return lote

    def baixar(self, codigo, quantidade, hoje):
        produto = self.buscar_produto(codigo)
        if produto is None:
            return None
        self.descartar_vencidos(hoje)
        if produto.quantidade() < quantidade:
            return None
        consumo = Lista()
        while quantidade > 0:
            lote = produto.lotes.primeiro()
            usado = min(lote.quantidade, quantidade)
            if usado > 0:
                consumo.adicionar((lote, usado))
            lote.quantidade -= usado
            quantidade -= usado
            if lote.quantidade == 0:
                produto.lotes.desenfileirar()
        self.verificar_minimo(produto)
        return consumo

    def descartar_vencidos(self, hoje):
        for produto in self.produtos:
            validos = Fila()
            while not produto.lotes.vazia():
                lote = produto.lotes.desenfileirar()
                if lote.validade and lote.validade < hoje:
                    self.perdas.adicionar((produto, lote))
                else:
                    validos.enfileirar(lote)
            produto.lotes = validos
            self.verificar_minimo(produto)

    def ajustar(self, codigo, numero, quantidade):
        produto = self.buscar_produto(codigo)
        if produto is None or quantidade < 0:
            return None
        for lote in produto.lotes:
            if lote.numero == numero:
                lote.quantidade = quantidade
                self.verificar_minimo(produto)
                return lote
        return None

    def verificar_minimo(self, produto):
        abaixo = produto.quantidade() < produto.minimo
        if abaixo:
            print(f"ALERTA: {produto.nome} com {produto.quantidade()} unidades, mínimo {produto.minimo}")
        return abaixo
