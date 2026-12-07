class Aluno:
    def __init__(self, nome, idade, peso, mensalidade):
        self.__nome = ""
        self.__idade = 0
        self.__peso = 0.0
        self.__mesalidade = True
        self.set_nome(nome)
        self.set_idade(idade)
        self.set_peso(peso)
        self.set_mensalidade(mensalidade)

    def get__nome(self): return self.__nome

    def get__idade(self): return self.__idade

    def get__peso(self): return self.__peso
    
    def get__mensalidade(self): return self.__mesalidade

    def set_nome(self, nome):
        if isinstance(nome, str) and len(nome) >=3 and len(nome) <80:
            self.__nome = nome
            
        else: 
            print("Nome fora de escopo ! Operação não realizada !")

    def set_idade(self, idade):
        if isinstance(idade, int) and idade >= 14 and idade <=80:
            self.__idade = idade
            print(f"Sua idade é {idade}.")
            print(f"\nParabéns a sua idade corresponde a idade necessária para o curso. \n")
        else:
            print(f"Sua idade é {idade}. ")
            print(f"\nInfelizmente a sua idade não corresponde aos requisitos do curso. \n")

    