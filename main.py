from datetime import date

from oficina.atendimento import Atendimento
from oficina.clientes import CadastroClientes
from oficina.diagnostico import marcar_defeito
from oficina.estoque import Estoque
from oficina.ordem_servico import OrdensServico
from oficina.pagamento import Caixa

hoje = date.today()

cadastro = CadastroClientes()
cadastro.cadastrar_cliente("Ana Souza", "123.456.789-00", "(19) 98888-1111")
cadastro.cadastrar_cliente("Carlos Lima", "987.654.321-00", "(19) 97777-2222")
cadastro.cadastrar_veiculo("123.456.789-00", "ABC1D23", "Onix", "Chevrolet", 2019)
cadastro.cadastrar_veiculo("123.456.789-00", "DEF4G56", "Gol", "Volkswagen", 2012)
cadastro.cadastrar_veiculo("987.654.321-00", "GHI7J89", "Uno", "Fiat", 2015)

estoque = Estoque()
estoque.cadastrar_produto("PAS01", "Pastilha dianteira", minimo=5)
estoque.cadastrar_produto("FLU01", "Fluido de freio", minimo=2)
estoque.comprar("PAS01", "L100", "AutoPeças Rio Claro", 60.0, 120.0, date(2026, 2, 10), None, 2)
estoque.comprar("PAS01", "L101", "Distribuidora Sul", 65.0, 130.0, date(2026, 7, 5), None, 6)
estoque.comprar("FLU01", "L200", "Distribuidora Sul", 20.0, 45.0, date(2025, 1, 15), date(2026, 1, 15), 3)
estoque.comprar("FLU01", "L201", "Distribuidora Sul", 22.0, 48.0, date(2026, 9, 1), date(2028, 9, 1), 5)

ordens = OrdensServico(estoque)
caixa = Caixa(estoque, ordens)
atendimento = Atendimento(boxes=1)

print("1. Chegada dos veículos")
for placa, queixa, guincho in (
    ("ABC1D23", "barulho no freio", False),
    ("GHI7J89", "motor falhando", True),
    ("DEF4G56", "barulho na suspensão", False),
):
    cliente, veiculo = cadastro.buscar_veiculo(placa)
    atendimento.chegar(veiculo.placa, cliente, queixa, guincho)
    tipo = "guincho" if guincho else "normal"
    print(f"   {veiculo.modelo} {veiculo.placa} ({cliente.nome}) chegou com {queixa}, fila {tipo}")

print("\n2. Chamada para o box e abertura da OS")
espera = atendimento.chamar()
os = ordens.abrir(espera, "João Mecânico")
print(f"   Chamado: {espera.placa}, OS {os.numero}, {os.mecanico}")

print("\n3. Diagnóstico")
marcar_defeito(os.diagnostico, "VEL01")
marcar_defeito(os.diagnostico, "PAS01")
os.diagnostico.exibir()

print("\n4. Peças e serviços")
ordens.adicionar_peca(os.numero, "PAS01", 4)
ordens.adicionar_peca(os.numero, "FLU01", 1)
ordens.adicionar_servico(os.numero, "Troca de pastilhas", 150.0)
ordens.adicionar_servico(os.numero, "Troca de velas", 80.0)
ordens.adicionar_servico(os.numero, "Alinhamento", 100.0)
ordens.remover_servico(os.numero, "Alinhamento")
for peca in os.pecas:
    print(f"   Peça {peca.codigo}: {peca.quantidade} un.")
for servico in os.servicos:
    print(f"   Serviço {servico.nome}: R$ {servico.valor:.2f}")

print("\n5. Fechamento da OS e pagamento")
if caixa.fechar(os.numero, "Carlos Lima", "PIX", 1, hoje) is None:
    print("   A OS não pode ser fechada antes da remontagem")
ordens.concluir_remontagem(os.numero)
pagamento = caixa.fechar(os.numero, "Carlos Lima", "Cartão", 3, hoje)
print(f"   Pago por {pagamento.pagador} no {pagamento.forma} em {pagamento.parcelas}x")
print(f"   Peças R$ {pagamento.valor_pecas:.2f}, mão de obra R$ {pagamento.valor_mao_de_obra:.2f}, total R$ {pagamento.total:.2f}")
print(f"   Data: {pagamento.data:%d/%m/%Y %H:%M}")

print("\nConsumo registrado")
for consumo in caixa.consumos:
    print(f"   {consumo.cliente.nome} / {consumo.placa}: {consumo.quantidade} un. de {consumo.produto.nome}, lote {consumo.lote.numero}, R$ {consumo.valor:.2f}")

print("\nPerdas por validade")
for produto, lote in estoque.perdas:
    print(f"   {produto.nome}, lote {lote.numero}, {lote.quantidade} un., venceu em {lote.validade:%d/%m/%Y}")

print("\nBox liberado")
proximo = atendimento.liberar_box()
print(f"   Próximo a ser atendido: {proximo.placa} ({proximo.queixa})")
