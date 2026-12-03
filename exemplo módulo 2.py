class Animal:    
    def __init__(self,nome):
        self.__nome = nome

    def get_nome(self):
            return self.__nome

    def fazer_som(self):
        return "......"

class Cachorro(Animal):
    def __init__(self, nome, raça):
        super().__init__(nome)
        self.__raça = raça
          
    def get_raça(self):
        return self.__raça 

    def emitir_som(self):
        return "Au Au !"
    
dog = Cachorro("Rex", "Labrador")
print(dog.get_nome())
print(dog.get_raça())
print(dog.emitir_som()) 

class Gato(Animal):
    def __init__(self,nome,raça):
        super().__init__(nome)
        self._raça = raça
    def get_raça(self):
        return self._raça

    def emitir_som(self):
        return "Miau Miau !"

cat = Gato("Chanin", "Cyanes")
print(cat.get_nome())
print(cat.get_raça())
print(cat.emitir_som())