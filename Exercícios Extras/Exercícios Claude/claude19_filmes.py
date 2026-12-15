class Filme:
    def __init__(self, nome, ano, nota):
        self.nome = nome
        self.ano = ano
        self.nota = nota

    def __str__(self):
        return f'{self.nome} ({self.ano}) - {self.nota}'

if __name__ == '__main__':

    filme1 = Filme('Matrix', 1999, 8.7)
    filme2 = Filme('Parasita', 2019, 8.5)

    print(filme1)
    print(filme2)