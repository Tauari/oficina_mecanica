from estruturas.arvore import NoArvore


class Componente:
    def __init__(self, nome, codigo=None):
        self.nome = nome
        self.codigo = codigo
        self.estado = "OK"

    def __str__(self):
        if self.codigo:
            return f"{self.nome} ({self.codigo}) - {self.estado}"
        return f"{self.nome} - {self.estado}"


def criar_arvore():
    veiculo = NoArvore(Componente("Veículo"))

    motor = veiculo.adicionar_filho(Componente("Motor"))
    ignicao = motor.adicionar_filho(Componente("Sistema de ignição"))
    ignicao.adicionar_filho(Componente("Vela", "VEL01"))
    ignicao.adicionar_filho(Componente("Bobina", "BOB01"))
    motor.adicionar_filho(Componente("Correia dentada", "COR01"))

    freios = veiculo.adicionar_filho(Componente("Freios"))
    freios.adicionar_filho(Componente("Pastilha dianteira", "PAS01"))
    freios.adicionar_filho(Componente("Disco dianteiro", "DIS01"))

    suspensao = veiculo.adicionar_filho(Componente("Suspensão"))
    suspensao.adicionar_filho(Componente("Amortecedor", "AMO01"))
    suspensao.adicionar_filho(Componente("Bandeja", "BAN01"))

    return veiculo


def marcar_defeito(arvore, item):
    componente = arvore.buscar(lambda componente: componente.nome == item or componente.codigo == item)
    if componente:
        componente.estado = "Com defeito"
    return componente
