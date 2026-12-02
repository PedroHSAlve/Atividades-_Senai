class Pessoa: 
    def __init__(self,nome):
        self.__nome = ""
        self.set_nome(nome)

    def set_nome(self, caracter):
        if len(caracter) >=2 and len(caracter) <100:
            self.__nome = caracter

        else:
            print("Este nome não atende aos requisitos !")

    def exibir(self):
        print(f"Nome do Usuário: {self.__nome}")
            
p1 = Pessoa("Pedro Henrique Silva Alves")


p1.exibir()    