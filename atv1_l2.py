class Pessoa():
    def __init__(self,nome,idade):
        self.nome = nome
        self.__idade = idade

    def consultar_idade(self):
        return self.__idade

    def alterar_idade(self,nova_idade):
        if nova_idade >= 0:
            self.__idade = nova_idade
        else:
            print("idade negativa? ta de sacanagem e")


pessoa1 = Pessoa("Arnaldo", 42)
print("Idade:", pessoa1.consultar_idade())

pessoa1.alterar_idade(35)