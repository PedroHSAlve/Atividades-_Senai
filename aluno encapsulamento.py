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

    def set_peso(self, peso):
        self.__peso = peso
        if peso >= 0:
            print(f" O peso deste aluno é de {peso}kg.")
        else: 
            print(f"Erro! não tem como um aluno possuir 0 kg. ")

    def set_mensalidade(self, mensalidade):
        if self.__mesalidade == mensalidade:
            if mensalidade == True:
                print("A mensalidade deste aluno foi paga com sucesso !")
            else:
                print("A mensalidade deste aluno ainda não foi paga !")

    def exibir(self):
        print(f"Aluno: {self.get__nome()}")
        print(f"Idade: {self.get__idade()}")
        print(f"O peso do aluno: {self.get__peso()}")
        print(f"A mensalidade do aluno está: {self.get__mensalidade()}")

a1 = Aluno("pedro", 19, 74, True)
a2 = Aluno("Carlos", 17, 68, False)   