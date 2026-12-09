class Animal:
    def __init__(self,nome,idade):
        self.nome = nome
        self.idade = idade
    def emitir_som(self):
        print("o animal esta emitindo um som")

class Cachorro(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome,idade)

    def exibir_dados(self):
        print("nome: ",self.nome)
        print("idade: ",self.idade)

    def emitir_som(self):
        return print("AU AU AU AU")

class Gato(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)

    def exibir_dados(self):
        print("nome: ",self.nome)
        print("idade: ",self.idade)  

    def emitir_som(self):
        return  print("MIAU MIAU MIAUUUU")

class Calopsita(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)

    def exibir_dados(self):
        print("nome: ",self.nome)
        print("idade: ",self.idade)  

    def emitir_som(self):
        return print("fiu fiu fiu fiu")

scooby = Cachorro("Scooby",5)
scooby.emitir_som()
Tom = Gato("Tom",5)
Tom.emitir_som()
Marcia = Calopsita("Marcia",18)
Marcia.emitir_som()
