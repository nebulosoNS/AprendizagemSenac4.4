class Pessoa():
    def __init__(self,nome,idade):
        self.nome = nome
        self.idade = idade

class Aluno(Pessoa):
    def __init__(self, nome, idade,matricula,nota):
        self.matricula = matricula
        self.nota = nota
        super().__init__(nome, idade)

    def apresentar(self):
        print("aluno")
        print("idade:", self.idade)
        print("Matricula: ", self.matricula)
        print("nota",self.nota)


class Professor(Pessoa):
    def __init__(self, nome, idade,disciplina,salario):
        self.disciplina = disciplina
        self.salario = salario
        super().__init__(nome, idade)

    def apresentar(self):
        print("professor")
        print("idade:", self.idade)
        print("disciplina: ", self.disciplina)
        print("salario: ",self.salario)

class Coordenador(Pessoa):
    def __init__(self, nome, idade,setor,salario):
        self.setor = setor
        self.salario = salario
        super().__init__(nome, idade)

    def apresentar(self):
        print("coordenador",self.nome)
        print("nome:", self.idade)
        print("idade: ", self.setor)
        print("setor: ",self.salario)

aluno1 = Aluno("Carlos", 17, 1234, 9.5)
professor1 = Professor("Roberto", 35, "Matemática", 4500)
coordenador1 = Coordenador("Marcos", 40, "Tecnologia", 6000)

aluno1.apresentar()
professor1.apresentar()
coordenador1.apresentar()