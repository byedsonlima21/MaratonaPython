class Conta:
    def __init__(self, numero, saldo=0):
        self.numero = numero
        self.saldo = saldo

    def sacar(self, valor):
        if self.saldo < valor:
            return 'Saldo insuficiente'
        else:
            self.saldo -= valor
            return f'Saldo: R$ {self.saldo:.2f}'

    def depositar(self, valor):
        if valor <= 0:
            return f'Opção inválida'
        else:
            self.saldo += valor
            return f'Saldo: R$ {self.saldo:.2f}'

    def __str__(self):
        return (f'N° da conta: {self.numero}\n'
                f'Saldo: R${self.saldo:.2f}\n')

c1 = Conta(1235, 100)
print(c1.depositar(150))
print(c1.sacar(200))
print(c1.sacar(500))

#CONSERTAR ESSA TROCA DE SALDO

c1.saldo = 120000
print(c1)
