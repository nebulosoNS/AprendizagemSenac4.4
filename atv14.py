class Produto():
    def __init__(self,nome,preco):
        self.nome = nome 
        self.preco = preco

class ProdutoFisico(Produto):
    def __init__(self,nome,preco,peso):
        super().__init__(nome,preco)
        self.peso = peso

    def calcular(self):
        return self.preco * 1.10


class ProdutoDigital(Produto):
    def __init__(self, nome, preco,tamanho):
        super().__init__(nome, preco)
        self.tamanho = tamanho

    def calcular(self):
        return self.preco * 1.05

produtos = [
    ProdutoFisico("Computador",3000,2.5),
    ProdutoFisico("Teclado",200,0.2),
    ProdutoDigital("Minecraft",120,"4GB"),
    ProdutoDigital("Cyberpunk 2077",250,"76GB"), 
]   

for produto in produtos:
    print("produto:", produto.nome)
    print(f"preco final: R$ {produto.calcular():.2f}")