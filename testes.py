import io
from contextlib import redirect_stdout
from datetime import date

from estruturas.lista import Lista
from estruturas.fila import Fila
from estruturas.arvore import NoArvore
from oficina.clientes import CadastroClientes
from oficina.atendimento import Atendimento
from oficina.diagnostico import criar_arvore, marcar_defeito
from oficina.estoque import Estoque
from oficina.ordem_servico import OrdensServico
from oficina.pagamento import Caixa

lista = Lista()
for n in (1, 2, 3):
    lista.adicionar(n)
assert list(lista) == [1, 2, 3]
assert lista.buscar(lambda n: n == 2) == 2
assert lista.buscar(lambda n: n == 9) is None
assert lista.remover(lambda n: n == 3) == 3
lista.adicionar(4)
assert list(lista) == [1, 2, 4]
assert lista.remover(lambda n: n == 1) == 1
assert list(lista) == [2, 4]

fila = Fila()
assert fila.vazia() and fila.desenfileirar() is None
fila.enfileirar("a")
fila.enfileirar("b")
assert fila.primeiro() == "a"
assert fila.desenfileirar() == "a"
assert fila.desenfileirar() == "b"
assert fila.vazia()
fila.enfileirar("c")
assert list(fila) == ["c"]

raiz = NoArvore("Veículo")
freios = raiz.adicionar_filho("Freios")
freios.adicionar_filho("Disco")
raiz.adicionar_filho("Motor")
saida = io.StringIO()
with redirect_stdout(saida):
    raiz.exibir()
assert saida.getvalue() == "Veículo\n    Freios\n        Disco\n    Motor\n"
assert raiz.buscar(lambda d: d == "Disco") == "Disco"
assert raiz.buscar(lambda d: d == "Vela") is None

cadastro = CadastroClientes()
assert cadastro.cadastrar_cliente("Ana", "111", "9999") is not None
assert cadastro.cadastrar_cliente("Outra Ana", "111", "8888") is None
assert cadastro.cadastrar_cliente("Caio", "222", "7777") is not None
assert cadastro.cadastrar_veiculo("111", "AAA1111", "Onix", "Chevrolet", 2019) is not None
assert cadastro.cadastrar_veiculo("222", "BBB2222", "Uno", "Fiat", 2015) is not None
assert cadastro.cadastrar_veiculo("222", "AAA1111", "Gol", "Volkswagen", 2010) is None
assert cadastro.cadastrar_veiculo("999", "CCC3333", "Ka", "Ford", 2018) is None
cliente, veiculo = cadastro.buscar_veiculo("BBB2222")
assert cliente.nome == "Caio" and veiculo.modelo == "Uno"
assert cadastro.buscar_veiculo("ZZZ0000") is None
assert cadastro.remover_veiculo("AAA1111").placa == "AAA1111"
assert cadastro.buscar_veiculo("AAA1111") is None
assert cadastro.remover_cliente("111").nome == "Ana"
assert cadastro.buscar_cliente("111") is None

atendimento = Atendimento(boxes=1)
atendimento.chegar("AAA1111", "Ana", "barulho no freio")
atendimento.chegar("BBB2222", "Caio", "motor falhando", guincho=True)
atendimento.chegar("CCC3333", "Bia", "não liga", guincho=True)
assert atendimento.chamar().placa == "BBB2222"
assert atendimento.chamar() is None
assert atendimento.liberar_box().placa == "CCC3333"
assert atendimento.liberar_box().placa == "AAA1111"
assert atendimento.liberar_box() is None
assert atendimento.livres == 1

arvore = criar_arvore()
assert marcar_defeito(arvore, "VEL01").nome == "Vela"
assert marcar_defeito(arvore, "Freios").estado == "Com defeito"
assert marcar_defeito(arvore, "XYZ") is None
saida = io.StringIO()
with redirect_stdout(saida):
    arvore.exibir()
assert "            Vela (VEL01) - Com defeito\n" in saida.getvalue()
assert "            Bobina (BOB01) - OK\n" in saida.getvalue()

hoje = date(2026, 11, 30)
estoque = Estoque()
estoque.cadastrar_produto("OLE", "Óleo", minimo=5)
estoque.comprar("OLE", "L1", "Fornec A", 10, 20, date(2026, 1, 1), date(2026, 6, 1), 4)
estoque.comprar("OLE", "L2", "Fornec A", 12, 25, date(2026, 2, 1), date(2027, 1, 1), 3)
estoque.comprar("OLE", "L3", "Fornec B", 11, 22, date(2026, 3, 1), None, 10)
with redirect_stdout(io.StringIO()):
    consumo = estoque.baixar("OLE", 5, hoje)
assert [(lote.numero, qtd) for lote, qtd in consumo] == [("L2", 3), ("L3", 2)]
assert [lote.numero for produto, lote in estoque.perdas] == ["L1"]
assert estoque.buscar_produto("OLE").quantidade() == 8
assert estoque.baixar("OLE", 100, hoje) is None
assert estoque.ajustar("OLE", "L3", 2).quantidade == 2
saida = io.StringIO()
with redirect_stdout(saida):
    assert estoque.verificar_minimo(estoque.buscar_produto("OLE"))
assert "ALERTA" in saida.getvalue()

estoque = Estoque()
estoque.cadastrar_produto("PAS", "Pastilha", minimo=0)
estoque.comprar("PAS", "P1", "Fornec A", 50, 100, date(2026, 1, 1), None, 2)
estoque.comprar("PAS", "P2", "Fornec A", 60, 120, date(2026, 2, 1), None, 5)
ordens = OrdensServico(estoque)
caixa = Caixa(estoque, ordens)
espera = Atendimento(1).chegar("AAA1111", "Ana", "barulho no freio")
numero = ordens.abrir(espera, "João").numero
assert ordens.adicionar_peca(numero, "PAS", 2).quantidade == 2
assert ordens.adicionar_peca(numero, "PAS", 1).quantidade == 3
assert ordens.adicionar_peca(numero, "PAS", 10) is None
assert ordens.adicionar_peca(numero, "XXX", 1) is None
ordens.adicionar_servico(numero, "Troca de pastilhas", 150)
ordens.adicionar_servico(numero, "Alinhamento", 80)
assert ordens.remover_servico(numero, "Alinhamento").nome == "Alinhamento"
assert caixa.fechar(numero, "Ana", "PIX", 1, hoje) is None
ordens.concluir_remontagem(numero)
assert caixa.fechar(numero, "Ana", "Cheque", 1, hoje) is None
assert caixa.fechar(numero, "Ana", "Cartão", 0, hoje) is None
pagamento = caixa.fechar(numero, "Ana", "Dinheiro", 5, hoje)
assert pagamento.parcelas == 1
assert pagamento.valor_pecas == 2 * 100 + 1 * 120
assert pagamento.total == 470
assert [(consumo.lote.numero, consumo.quantidade) for consumo in caixa.consumos] == [("P1", 2), ("P2", 1)]
assert estoque.buscar_produto("PAS").quantidade() == 4
assert ordens.buscar(numero) is None

numero = ordens.abrir(espera, "João").numero
ordens.adicionar_peca(numero, "PAS", 1)
assert ordens.remover_peca(numero, "PAS").codigo == "PAS"
assert ordens.buscar(numero).pecas.inicio is None

print("ok")
