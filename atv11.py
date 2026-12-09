
class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print("deposito realizado")

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print("saque realizado")
        else:
            print("sem saldo")


class ContaCorrente(ContaBancaria):
    def __init__(self, titular, saldo):
        super().__init__(titular, saldo)

    def sacar(self, valor):
        if valor <= self.saldo + 500:
            self.saldo -= valor
            print("saque na conta corrente")
        else:
            print("Limite excedido")


class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo):
        super().__init__(titular, saldo)

    def render_juros(self):
        self.saldo += self.saldo * 0.05
        print("Juros de 5%")


# Criando as contas
conta1 = ContaCorrente("arnaldo", 1000)
conta2 = ContaPoupanca("jeovane", 2000)

# Testando conta corrente
print("Conta Corrente")
conta1.depositar(200)
conta1.sacar(1500)
print("Saldo:", conta1.saldo)

print("-------------------")

# Testando conta poupança
print("Conta Poupança")
conta2.depositar(500)
conta2.sacar(200)
conta2.render_juros()
print("Saldo:", conta2.saldo)
