class Item:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.valor = preco
        self.quantidade = quantidade
        self.valor_subtotal = self.valor * self.quantidade

    def __str__(self):
        return (f'Item: {self.nome.title()}\n'
                f'Total: R$ {self.valor_subtotal:.2f}\n')

class Carrinho:
    def __init__(self):
        self.lista = []

    def adicionar(self, item: Item):
        self.lista.append(item)

    def remover_item(self, nome):
        for item in self.lista:
            if item.nome == nome.lower():
                self.lista.remove(item)

    def calcular_total(self):
        total = 0
        for item in self.lista:
            total += item.valor_subtotal
        return total

    def produto_mais_caro(self):
        produto = max(self.lista, key=lambda x: x.valor_subtotal)
        return produto


i1 = Item('caderno', 12.0, 3)
i2 = Item('caneta', 2.5, 10)
i3 = Item('mochila', 90.0, 1)

carrinho = Carrinho()

carrinho.adicionar(i1)
carrinho.adicionar(i2)
carrinho.adicionar(i3)

mais_caro = carrinho.produto_mais_caro()
print(f'Total: R$ {carrinho.calcular_total():.2f}')
print(f'Maior subtotal: {mais_caro.nome} (R$ {mais_caro.valor_subtotal:.2f})')

# 2. Ação de remover
carrinho.remover_item('caneta')

# 3. Depois da remoção (chama calcular_total() novamente no novo estado)
print(f'Total após remover: R$ {carrinho.calcular_total():.2f}')