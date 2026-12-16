class Carro:
    def __init__(self, marca, modelo, velocidade, consumo_combustível):
        self.__marca = " "
        self.__modelo = " "
        self.__velocidade = 0
        self.__consumo_combustível = 0.0
        self.set_marca(marca)
        self.set_modelo(modelo)
        self.set_velocidade(velocidade)
        self.set_consumo_combustível(consumo_combustível)

    def get__marca(self): return self.__marca
    def get__modelo(self): return self.__modelo
    def get__velocidade(self): return self.__velocidade
    def get__consumo_combustível(self): return self.__consumo_combustível

    def set_marca(self, marca):
        if isinstance(marca, str) and len(marca) >=1 and len(marca) <100:
            self.__marca = marca
        else: 
            print("\n Nome fora de escopo! tente novamnete !")

    def set_modelo(self, modelo):
        if isinstance(modelo, str) and len(modelo) >=1 and len(modelo) <100:
            self.__modelo = modelo
        else: 
            print("\n Nome fora de escopo! tente novamnete !")

    def set_velocidade(self, velocidade, acelerar):
        self.__velocidade = velocidade
        if velocidade == 0:
            print("\n Este veículo está parado!")

        elif velocidade >0:
            print(f"\n Velocidade atual é de: {self.get__velocidade}")
            self.__velocidade = acelerar
            acelerar = velocidade + 10 
            print(f"\n Velocidade aumentando {acelerar}")

    def set_consumo_combustível(self, consumo):
        self.__consumo_combustível = consumo
        consumo -= self.__velocidade
        if consumo >= 1:
            print(f"\n Você possui gasolina no tanque {consumo}L.\n")
        else:
            print("\n Seu veículo está sem combustível !\n")

class CarroAutomático(Carro):
    def __init__(self, marca, modelo, velocidade, marcha):
        super().__init__(marca,modelo, velocidade)
        self.__marcha = " "
        self.set_marcha(marcha)

    def get__marcha(self): return self.__marcha

    def set_marcha(self, marcha):
        self.__marcha = marcha

        marcha = input("Escolha uma marcha [P, R, N, D] ")

        if marcha == "P": 
            self.__velocidade -= 10
            print(f"A marcha escolhida foi [P] sua velocidade atual é {self.__velocidade}km/h ")

        elif marcha == "R":
            self.__velocidade += 10 
            print(f"A marcha escolhida foi [R] sua velocidade atual é {self.__velocidade} ")

        elif marcha == "N":
            print(f"A marcha escolhida foi [N] sua velocidade atual é 0km/h ")

        elif marcha == "D":
            self.__velocidade += 10 
            print(f"A marcha escolhida foi [D] sua velocidade atual é {self.__velocidade} ")

    def exibir(self):
        print(f"\n Marca: {self.get__marca()}")
        print(f"\n Modelo: {self.get__modelo()}")
        print(f"\n Velocidade: {self.get__velocidade()} km/h")
        print(f"\n Consumo de combustível: {self.get__consumo_combustível()} L")
        print(f"\n Marcha atual: {self.get__marcha()}")

c1 = Carro("Chevrolet", "Onix", 0, 50)
