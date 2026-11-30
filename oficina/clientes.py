from estruturas.lista import Lista


class Veiculo:
    def __init__(self, placa, modelo, marca, ano):
        self.placa = placa
        self.modelo = modelo
        self.marca = marca
        self.ano = ano


class Cliente:
    def __init__(self, nome, cpf, telefone):
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.veiculos = Lista()


class CadastroClientes:
    def __init__(self):
        self.clientes = Lista()

    def cadastrar_cliente(self, nome, cpf, telefone):
        if self.buscar_cliente(cpf):
            return None
        cliente = Cliente(nome, cpf, telefone)
        self.clientes.adicionar(cliente)
        return cliente

    def buscar_cliente(self, cpf):
        return self.clientes.buscar(lambda cliente: cliente.cpf == cpf)

    def remover_cliente(self, cpf):
        return self.clientes.remover(lambda cliente: cliente.cpf == cpf)

    def cadastrar_veiculo(self, cpf, placa, modelo, marca, ano):
        cliente = self.buscar_cliente(cpf)
        if cliente is None or self.buscar_veiculo(placa):
            return None
        veiculo = Veiculo(placa, modelo, marca, ano)
        cliente.veiculos.adicionar(veiculo)
        return veiculo

    def buscar_veiculo(self, placa):
        for cliente in self.clientes:
            veiculo = cliente.veiculos.buscar(lambda veiculo: veiculo.placa == placa)
            if veiculo:
                return cliente, veiculo
        return None

    def remover_veiculo(self, placa):
        achado = self.buscar_veiculo(placa)
        if achado is None:
            return None
        cliente, veiculo = achado
        return cliente.veiculos.remover(lambda v: v is veiculo)
