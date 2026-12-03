class Produto:
    def __init__(self, nome, preço, estoque):
        self.__nome = ""
        self.__preço = 0.0
        self.__estoque = 0

    def get__nome(self): return self.__nome

    def get__preço(self): return self.__preço

    def get__estoque(self): return self.__estoque
        
    def get__estoque(self):
        self.__estoque *= self.__preço
        


    def set_nome(self, nome):
        if isinstance(nome, str) and len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("Nome fora de escopo, operação não realizada!")

    def set_preço(self, preço):
        if isinstance(preço, (int, float)) and preço > 0:
            self.__preço = preço
        else:
            print("Preço fora de escopo, operação não realizada!")

    def set_estoque(self, estoque):
        if isinstance(estoque, int) and estoque >= 0:
            self.__estoque = estoque
        else:
            print("Estoque inválido!")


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
