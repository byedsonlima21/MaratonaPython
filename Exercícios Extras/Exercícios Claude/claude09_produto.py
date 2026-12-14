class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def valor_total(self):
        return self.preco * self.quantidade

    def __str__(self):
        return f'{self.nome.capitalize()}: R$ {self.preco * self.quantidade:.2f}'

p1 = Produto('caneta', 2.5, 10)
p2 = Produto('caderno', 15, 4)
p3 = Produto('mochila', 90, 2)
p4 = Produto('mesa', 990, 3)

produtos = [p1, p2, p3, p4]
total_geral = 0

for produto in produtos:
    print(produto)
    total_geral += produto.valor_total()
print(f'Valor Total: R${total_geral:.2f}')
