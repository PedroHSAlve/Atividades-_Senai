class Produto:
    def __init__(self, nome, preço, estoque):
        self.__nome = ""
        self.__preço = 0.0
        self.__estoque = 0
        self.set_estoque(estoque)
        self.set_nome(nome)
        self.set_preço(preço)
        self.set_total()

    def get__nome(self): return self.__nome

    def get__preço(self): return self.__preço

    def get__estoque(self): return self.__estoque

    def get__total(self): return self.__total
        
    def set_total(self):
        self.__total = self.__preço * self.__estoque
        
    def set_nome(self, nome):
        if isinstance(nome, str) and len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("Nome fora de escopo, operação não realizada!")

    def set_preço(self, valor):
        if valor >= 0:
            self.__preço = valor
        else:
            print("Preço não pode ser zero")

    def set_estoque(self, qtd):
        if qtd >=0:
            self.__estoque = qtd
        else:
            print("Estoque não pode ser zero ")


    def exibir(self):
        print(f"Produtos: {self.get__nome()}")
        print(f"Preço: {self.get__preço():.2f}")
        print(f"Total do Estoque: {self.get__estoque()} unidades.")
        print(f"O valor total do produto é : {self.get__total():.2f}")  
        print("-" * 80)    

p1 = Produto("Arroz", 5.99, 30)
p2 = Produto("Macarrão", 8.50, 80)

p1.exibir()
p2.exibir()

from datetime import date
class ProdutoPerecivel(Produto):   # herda o Produto

    def __init__(self, nome, preço, estoque, data_validade):
        super(). __init__(nome, preço, estoque)
        self.__validade = data_validade

    def get_validade(self):
        return self.__validade

    def set_data_validade(self, data):   # valida o tipo
        if isinstance(data, date):
            self.__validade = data

        else:
            print("data_validade deve ser um objeto date(aaaa, mm, dd )")

    def esta_vencido(self):
        # Retorna True se o produto estiver vencido    
        return date.today() > self.__validade

    def exibir(self):
        super().exibir()
        print(f"validade {self.__validade}")
        if self.esta_vencido():
            print("Produto Vencido !")
        else:
            print("Produto dentro do prazo !")

pp1 = ProdutoPerecivel("Macarrão", 8.50, 80, date(2026, 10, 20))
pp1.exibir()

class ProdutoEletronico(Produto):
    def __init__(self, nome, preço, estoque, garantia):
        super().  __init__(nome,preço, estoque)
        self.__garantia = ""
        self.tempo_garantia(garantia)

    def get_garantia(self): 
        return self.__garantia

    def tempo_garantia(self, meses):
        if meses >=0:
            self.__garantia = meses
        else:
            print("Não foi feita a garntia do produto !")

    def exibir(self):
        super().exibir()
        print(f"A garantia do produto é de {self.__garantia} meses.")
        if self.__garantia >= 12:
            prazo = self.__garantia
            prazo /= 12
            print(f" A sua garantia do produto é de {prazo} anos.")
        else:
            print("Sua garantia do produto não chegará a um ano ou mais.")

pg1 = ProdutoEletronico("televisão", 150, 20, 24)
pg1.exibir()

class CarrinhoDeCompra:
    def __init__(self):
        self.itens = []

    def adicionar(self, produto, qtd):
        self.itens.append((produto, qtd))

    def total(self):
        return sum(p.preço * q for p, q in self.itens)

    def remover(self,produto):
        self.itens = [(p, q) for p, q in self.itens if p != produto]

    def exibir(self):
        for p in self.itens:
            print(f"{p[0].get__nome()} - Quantidade: {p[1]} - Preço unitário: {p[0].get__preço():.2f}")

carrinho = CarrinhoDeCompra()
carrinho.adicionar(p1, 2)
carrinho.adicionar(pp1, 3)
carrinho.exibir()