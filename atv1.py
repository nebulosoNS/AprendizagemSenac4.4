class Pessoa():
    def __init__(self,nome, idade,cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf

class Aluno(Pessoa):

    def __init__(self,nome,idade,cpf,matricula):
        super().__init__(nome,idade,cpf)
        self.matricula = matricula

    def exibir_dados(self):
        print("nome ",self.nome)
        print("idade ",self.idade)
        print("cpf: ",self.cpf)
        print("matricula:",self.matricula)

aluno1 = Aluno("Arnaldo","37","12345678912","20261000")

aluno1.exibir_dados()