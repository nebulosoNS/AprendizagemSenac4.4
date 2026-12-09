
class Transporte:
    def __init__(self, capacidade, velocidade_max):
        self.capacidade = capacidade
        self.velocidade_maxima = velocidade_max


class Onibus(Transporte):
    def __init__(self, capacidade, velocidade_max):
        super().__init__(capacidade, velocidade_max)

    def iniciar_viagem(self):
        print("o onibus esta iniciadn viagem")


class Aviao(Transporte):
    def __init__(self, capacidade, velocidade_max):
        super().__init__(capacidade, velocidade_max)

    def iniciar_viagem(self):
        print("O avião esta decolando")


class Navio(Transporte):
    def __init__(self, capacidade, velocidade_max):
        super().__init__(capacidade, velocidade_max)

    def iniciar_viagem(self):
        print("O navio esta partindo")


def realizar_viagem(transporte):
    print("Capacidade:", transporte.capacidade)
    print("Velocidade maxima:", transporte.velocidade_maxima)
    transporte.iniciar_viagem()


# Criando os objetos
onibus1 = Onibus(50, 120)
aviao1 = Aviao(200, 900)
navio1 = Navio(500, 80)

# Realizando as viagens
realizar_viagem(onibus1)
realizar_viagem(aviao1)
realizar_viagem(navio1)
