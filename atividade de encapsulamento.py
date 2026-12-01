class Produto:
    def __init__(self, nome, preço, estoque):
        self.__nome = nome
        self.__preço = preço
        self.__estoque = estoque 


    def get__nome(self):
        return self.__nome

    def get__preço(self):
        return self.__preço

    def get__estoque(self):
        self.__estoque *= self.__preço
        return self.__estoque

    def exibir(self):
        print(f"Produtos: {self.get__nome()}")
        print(f"Preço: {self.get__preço()}")
        print(f"Total do Estoque: {self.get__estoque():.2f}")
        print("-" * 80)    

p1 = Produto("Arroz", 5.99, 30)
p2 = Produto("MAcarrão", 8.50, 80)

print(type(p1))
print(p1)
print(p1 == p2)

p1.exibir()
p2.exibir()