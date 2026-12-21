from rich import print

class Conta:
    def __init__(self, nome, numero, saldo=0):
        self._nome = nome
        self.numero = numero
        self._saldo = saldo if saldo >= 0 else 0

    @property
    def nome(self):
        return self._nome.title().strip()

    @property
    def saldo(self):
        return self._saldo

    def sacar(self, valor):
        if valor <= 0:
            return 'Valor inválido para saque'
        elif self._saldo < valor:
            return 'Saldo insuficiente'
        else:
            self._saldo -= valor
            return f'Saldo: R$ {self._saldo:.2f}'

    def depositar(self, valor):
        if valor <= 0:
            return 'Opção inválida'
        else:
            self._saldo += valor
            return f'Saldo: R$ {self._saldo:.2f}'

    def __str__(self):
        return (f'Nome: {self.nome}\nN° da conta: {self.numero}\n'
                f'Saldo: R$ {self._saldo:.2f}\n')

c1 = Conta('edson', 1235, 100)
print(c1.depositar(150))
print(c1.sacar(200))
print(c1.sacar(500))

print()
try:
    c1.saldo = 1200740000
except AttributeError:
    print('[red]Você tentou invadir o código[/]')
print()
print(c1.sacar(-50))
print(f'Resultado final da Conta de número [bold blue]{c1.numero}[/]')
print(c1)