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
            print(f"{p[0].nome} - Quantidade: {p[1]} - Preço unitário: {p[0].preço}")
        