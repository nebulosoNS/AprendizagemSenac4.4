class Funcionario:
    def __init__(self,nome, salario):
        self.nome = nome
        self.salario = salario

    def calcular_salario(self):
        return self.salario

class Gerente(Funcionario):
    def __init__(self,nome) :
        super().__init__(nome,5000)
        self.bonus = 1500

    def exibir_dados(self):
        print("nome: ",self.nome)
        print("salario", self.salario)
        print("Bonus", self.bonus)

class Desenvolvedor(Funcionario):
    def __init__(self, nome):
        super().__init__(nome, 3500)
        self.linguagem_programacao = "C+"

    def exibir_dados(self):
        print("nome: ",self.nome)
        print("salario", self.salario)
        print("linguagem de programacao ", self.linguagem_programacao)    


while True:
    print("1 - Gerente")
    print("2 - Desenvolvedor")
    print("3 - Sair")

    opcao = int(input("Escolha "))

    if opcao == 4:
        break

    nome = input("digite seu nome ")

    if opcao == 1:
        funcionario = Gerente(nome)

    elif opcao == 2:
        funcionario = Desenvolvedor(nome)

    else:
        print("opcao invalida")
        continue

    print("Nome:", funcionario.nome)
    print("Salário: R$", funcionario.calcular_salario())

    funcionario.exibir_dados()