class Livro:
    def __init__(self, nome, autor):
        self.nome = nome
        self.autor = autor
        self.disponivel = True

class Biblioteca:
    def __init__(self):
        self.catalogo =  []

    def adc_livro(self, livro: Livro):
        self.catalogo.append(livro)

    def emprestar(self, item: str):
        for livro in self.catalogo:
            if livro.nome.lower() == item.lower():
                if livro.disponivel:
                    livro.disponivel = False
                    return f'Emprestado: {livro.nome}'
                else:
                    return f'Indisponível: {livro.nome}'
        else:
            return f'Não encontrado: {item}'


    def devolver(self, item: str):
        for livro in self.catalogo:
            if livro.nome.lower() == item.lower():
                livro.disponivel = True

    def disponiveis(self):
        livros_disponiveis = []
        for livro in self.catalogo:
            if livro.disponivel == True:
                livros_disponiveis.append(livro.nome)
        return f'Disponíveis: {', '.join(livros_disponiveis)}'

livro1 = Livro('Dom Casmurro', 'Machado de Assis')
livro2 = Livro('O Cortiço', 'Aluísio Azevedo')
livro3 = Livro('Iracema', 'José de Alencar')

biblioteca = Biblioteca()

biblioteca.adc_livro(livro1)
biblioteca.adc_livro(livro2)
biblioteca.adc_livro(livro3)

print(biblioteca.emprestar('Dom Casmurro'))
print(biblioteca.emprestar('Dom Casmurro'))
print(biblioteca.emprestar('Vidas Secas'))

print(biblioteca.disponiveis())