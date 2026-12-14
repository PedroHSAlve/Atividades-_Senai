class Conta:
    def __init__(self, titular,saldo):
        self.__titular = " "
        self.__saldo = 0.0
        self.set_titular(titular)
        self.set_saldo(saldo)

    def get_titular(self): return self.__titular
    def get_saldo(self): return self.__saldo

    def set_titular(self, titular):
        if isinstance(titular, str) and len(titular) >=5 and len(titular) <=80:
            self.__titular = titular

        else: 
            print("\n Nome fora de escopo ! Verifique se suas informações estão corretas !")
            