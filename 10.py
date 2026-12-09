class Instrumento():
    def tocar(self):
        pass

class Violao(Instrumento):
    def tocar(self):
        print("o violao toca suas cordas")

class Piano(Instrumento):
    def tocar(self):
        print("o piano toca suas notas ")

class Bateria(Instrumento):
    def tocar(self):
        print("bara ba dum")

instrumentos = [
    Violao(),
    Piano(),
    Bateria()
]

for instrumento in instrumentos:
    instrumento.tocar()