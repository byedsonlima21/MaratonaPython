class Livro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def __str__(self):
        return f'{self.titulo}, {self.autor} ({self.paginas} páginas)'

livro1 = Livro('Dom Casmurro', 'Machado de Assis', 256)
livro2 = Livro('O Cortiço', 'Aluísio Azevedo', 240)
print()
print(livro1)
print(livro2)