class Circulo:
    def __init__(self,raio):
        self.raio = raio

    def calcular_area(self):
        self.area = 3.14 * self.raio ** 2
        return self.area

    def calcular_perimetro(self):
        return 2 * 3.14 * self.raio

    def exibir(self):
        print("Dados do cículo: ")
        print(f"Raio: {self.raio}")
        print(f"Área: {self.calcular_area()}")
        print(f"Perímetro: {self.calcular_perimetro():.2f}")


c1 = Circulo(15)

c1.exibir()


class Produto: 
    def __init__(self, nome, preço, estoque):
        self.nome = nome
        self.preço = preço              #Nenhuma Validação
        self.estoque = estoque          #Nenhuma Validação

p = Produto("Notebook", 500, 10)

#Valores Inválidos Aceitos