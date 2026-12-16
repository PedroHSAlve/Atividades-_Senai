class Carro:
    def __init__(self, marca, modelo, velocidade, autonomia,  tanque, distancia):
        self.__marca = " "
        self.__modelo = " "
        self.__velocidade = 0
        self.__autonomia = 0
        self.__distancia = 0.0
        self.__tanque = 0.0
        self.set_marca(marca)
        self.set_modelo(modelo)
        self.set_velocidade(velocidade)
        self.set_autonomia(autonomia)
        self.set_tanque(tanque)
        self.set_distancia(distancia)


    def get__marca(self): return self.__marca
    def get__modelo(self): return self.__modelo
    def get__velocidade(self): return self.__velocidade
    def get__autonomia(self): return self.__autonomia
    def get__distancia(self): return self.__distancia
    def get__tanque(self): return self.__tanque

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

    def set_velocidade(self,velocidade):
        if velocidade == 0:
            print("\n Este veículo está parado!")
        else:
            print("\n O veículo nao pode ter uma velocidade diferente de 0km/h, pois ele está parado !")
    
    def set_autonomia(self, autonomia):
        if autonomia > 0:
            self.__autonomia = autonomia
        else:
            print("\n A autonomia do veículo não pode ser menor que 0km/h !")

    def set_tanque(self, tanque):
        if tanque > 0:
            self.__tanque = tanque
        else:
            print("\n O tanque do veículo não pode ser menor que 0L !")

    def set_distancia(self, distancia):
        if distancia > 0:
            self.__distancia = distancia
        else:
            print("\n A distância percorrida nao pode ser menor que 0!")    
        self.consumo = self.__distancia / self.get__autonomia()
        self.__tanque -= self.consumo
        if self.__tanque >= 1 :
            print(f"\n Gasolina Consumida: {self.get__tanque():.2f}L.\n")
        else:
            print("\n Seu veículo está sem combustível !\n")

                
    def acelerar(self, acelerar):
        if acelerar > 0:        
            self.__velocidade += acelerar
            print(f"\n Velocidade atual é de: {self.get__velocidade()}")

    def exibir(self):
            print(f"\n Marca: {self.get__marca()}")
            print(f"\n Modelo: {self.get__modelo()}")
            print(f"\n Velocidade: {self.get__velocidade()} km/h")
            print(f"\n Consumo de combustível: {self.get__autonomia()} Km/L")
            print(f"\n Tanque atual: {self.get__tanque():.2f} L")
c1 = Carro("Chevrolet", "Onix", 10, 12, 30, 50)
c1.exibir()

class CarroAutomático(Carro):
    def __init__(self, marca, modelo, velocidade, distancia, marcha, tanque):
        super().__init__(marca, modelo, velocidade, distancia, tanque)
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
        print(f"\n Consumo de combustível: {self.get__autonomia()} Km/L")
        print(f"\n Marcha atual: {self.get__marcha()}")
        print(f"\n Tanque atual: {self.get__tanque()} L")


