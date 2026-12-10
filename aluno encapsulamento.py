class Aluno:
    def __init__(self, nome, idade, peso, mensalidade, ativo):
        self.__nome = ""
        self.__idade = 0
        self.__peso = 0.0
        self.__mensalidade = 0.0
        self.__ativo = True
        self.set_nome(nome)
        self.set_idade(idade)
        self.set_peso(peso)
        self.set_mensalidade(mensalidade)
        self.set_ativo(ativo)

    def get__nome(self): return self.__nome

    def get__idade(self): return self.__idade

    def get__peso(self): return self.__peso
    
    def get__mensalidade(self): return self.__mensalidade

    def get__ativo(self): return self.__ativo

    def set_nome(self, nome):
        if isinstance(nome, str) and len(nome) >=3 and len(nome) <80:
            self.__nome = nome
            
        else: 
            print("\nNome fora de escopo ! Operação não realizada !\n")

    def set_idade(self, idade):
        if isinstance(idade, int) and idade >= 14 and idade <=80:
            self.__idade = idade
            print(f"\nParabéns a sua idade corresponde a idade necessária para o curso. \n")
        else:

            print(f"\nInfelizmente a sua idade não corresponde aos requisitos do curso. \n")

    def set_peso(self, peso):
        self.__peso = peso
        if peso >= 0:
            print(f"\n Este aluno corresponde ao peso requirido. \n")
        else: 
            print(f"\nErro! não tem como um aluno possuir 0 kg. \n")

    def set_mensalidade(self, mensalidade):
        
        if mensalidade > 0:
            self.__mensalidade = mensalidade
            print(f"\nEste aluno possui preço de mensalidade disponível!\n")

        else:
            print("\nEste aluno não possui preço de mensalidade ! Consulte a secretaria !\n")

    def set_ativo(self, ativo):
        self.set_ativo = ativo
        if ativo == True:
            print("\nA matricula deste aluno já foi renovada!\n")
        else:
            print("\nA matrícula deste aluno ainda não foi renovada !\n")

    def exibir(self):
        print(f"Aluno: {self.get__nome()}")
        print(f"Idade: {self.get__idade()}")
        print(f"O peso do aluno: {self.get__peso()}")
        print(f"A mensalidade do aluno é: {self.get__mensalidade()}")
        print(f"A situação deste aluno está: {self.get__ativo()}")


a1 = Aluno("pedro", 19, 74, 415.90 , True)
a2 = Aluno("Carlos", 17, 68, 380.55 , False)   

a1.exibir()

a2.exibir()