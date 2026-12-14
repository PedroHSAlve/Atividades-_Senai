class Conta:
    def __init__(self, titular,saldo):
        self.__titular = " "
        self.__saldo = 0.0
        self.set_titular(titular)
        self.set_saldo(saldo)

    def get_titular(self): return self.__titular
    def get_saldo(self): return self.__saldo

    def set_titular(self, titular):
        if isinstance(titular, str) and len(titular) >=1 and len(titular) <=80:
            self.__titular = titular

        else: 
            print("\n Nome fora de escopo ! Verifique se suas informações estão corretas !")

    def set_saldo(self, saldo):
        if isinstance(saldo, float) and saldo > 0:
            self.__saldo = saldo

        else:
            print("\n Atenção, você não possui saldo nesta conta bancária !")

    def exibir(self):
        print(f"\n Titular: {self.get_titular()}")
        print(f"\n Saldo: R$ {self.get_saldo():.2f}")

class ContaCorrente(Conta):
    def __init__(self, titular, saldo, limite):
        super().__init__(titular, saldo)
        self.__limite = 0.0
        self.set_limite(limite)

    def get_limite(self): return self.__limite

    def set_limite(self, limite):
        if isinstance(limite, float) and limite > 0:
            self.__limite = limite

        else:
            print("\n Limite inválido ! Verifique se suas informações estão corretas !") 

    def exibir_limite(self):
        print(f"\n O limite da conta corrente é: R$ {self.get_limite():.2f}")

class ContaPoupanca(Conta):
    def __init__(self, titular, saldo, rendimento):
        super().__init__(titular, saldo)
        self.__rendimento = 0.0
        self.set_rendimento(rendimento)

    def get_rendimento(self): return self.__rendimento

    def set_rendimento(self, rendimento):
        if isinstance(rendimento, float) and rendimento > 0:
            self.__rendimento = rendimento

        else:
            print("\n Rendimento inválido ! Verifique se suas informações estão corretas !")    

    def exibir_rendimento(self):
        rendimento = self.get_saldo() * (self.get_rendimento() / 100)
        print(f"\n O rendimento da conta poupança é: R$ {rendimento:.2f}")

t1 =Conta("João", 2500.80)
t1.exibir()

c1 = ContaCorrente("João", 2500.80, 1000.00)
c1.exibir_limite()

p1 = ContaPoupanca("João", 2500.80, 2.5)
p1.exibir_rendimento()