class Filmes:
    def __init__(self, nome, ano, nota):
        self.nome = nome
        self.ano = ano
        self.nota = nota

    def __str__(self):
        return f'{self.nome} ({self.ano}) - {self.nota}'


filme1 = Filmes('Matrix', 1999, 8.7)
filme2 = Filmes('Parasita', 2019, 8.5)

print(filme1)
print(filme2)