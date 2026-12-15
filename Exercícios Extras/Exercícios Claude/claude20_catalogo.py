from claude19_filmes import Filme

class Catalogo:
    def __init__(self):
        self.lista_filmes = []

    def adc_filme(self, filmes: Filme):
        self.lista_filmes.append(filmes)

    def maior_nota(self):
        maior_nota = max(self.lista_filmes, key = lambda filme: filme.nota)
        return maior_nota

    def media_das_notas(self):
        cont = 0
        for filme in self.lista_filmes:
            cont += filme.nota
        media = cont / len(self.lista_filmes)
        return media

    def recentes(self):
        lista_recentes = []
        for filme in self.lista_filmes:
            if filme.ano >= 2010:
                lista_recentes.append(str(filme))
        return ', '.join(lista_recentes)

    def __str__(self):
        return (f'Melhor filme: {self.maior_nota()}\n'
                f'Media das notas: {self.media_das_notas():.2f}\n'
                f'Depois de 2010: {self.recentes()}\n')


filme1 = Filme('Matrix', 1999, 8.7)
filme2 = Filme('Parasita', 2019, 8.5)
filme3 = Filme('Interestelar', 2014, 8.6)
filme4 = Filme('O Poderoso Chefão', 1972, 9.2)
filme5 = Filme('Cidade de Deus', 2002, 8.6)
filme6 = Filme('A Origem', 2010, 8.8)
filme7 = Filme('O Senhor dos Anéis: O Retorno do Rei', 2003, 9.0)
filme8 = Filme('Clube da Luta', 1999, 8.8)
filme9 = Filme('Pulp Fiction: Tempo de Violência', 1994, 8.9)
filme10 = Filme('A Viagem de Chihiro', 2001, 8.6)

catalogo = Catalogo()
catalogo.adc_filme(filme1)
catalogo.adc_filme(filme2)
catalogo.adc_filme(filme3)
catalogo.adc_filme(filme4)
catalogo.adc_filme(filme5)
catalogo.adc_filme(filme6)
catalogo.adc_filme(filme7)
catalogo.adc_filme(filme8)
catalogo.adc_filme(filme9)
catalogo.adc_filme(filme10)

print(catalogo)