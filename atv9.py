class Funcionario():
    def __init__(self, nome,salario):
        self.nome =  nome
        self.salario = salario

class CLT(Funcionario):
    def calcular_pagamento(self):
        return self.salario * 0.9

class PJ(Funcionario):
    def calcular_pagamento(self):
        return self.salario * 1.15


funcionarios = [

    CLT("arnaldo",1500),
    PJ("romualdo",5000)
]

for funcionario in funcionarios:
    print("nome:", funcionario.nome)
    print("PAGAMENTO:",funcionario.calcular_pagamento())