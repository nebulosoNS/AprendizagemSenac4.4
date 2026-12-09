class Veiculo:
    def __init__(self,marca,modelo,ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

class Carro(Veiculo):
    def __init__(self,marca,modelo,ano,portas):
        self.portas = portas
        super().__init__(marca,modelo,ano)

    def exibir_dados(self):
        print("marca:", self.marca)
        print("modelo:", self.modelo)
        print("ano:", self.ano)
        print("portas: ",self.portas)

class Moto(Veiculo):
    def __init__(self,marca,modelo,ano,cilindradas):
        self.cilindradas = cilindradas
        super().__init__(marca,modelo,ano)

    def exibir_dados(self):
        print("marca:", self.marca)
        print("modelo:", self.modelo)
        print("ano:", self.ano)
        print("portas: ",self.cilindradas)   

class Caminhao(Veiculo):
    def __init__(self,marca,modelo,ano,capacidade):
        self.capacidade = capacidade
        super().__init__(marca,modelo,ano)

    def exibir_dados(self):
        print("marca:", self.marca)
        print("modelo:", self.modelo)
        print("ano:", self.ano)
        print("capacidade de carga: ",self.capacidade)

carro1 = Carro("toyota","corolla",2026,4)
moto1 = Moto("falco","naolembro",2026,205)
caminhao = Caminhao("volvo","volvo scar",2026,"200tb")

carro1.exibir_dados()
moto1.exibir_dados()
caminhao.exibir_dados()