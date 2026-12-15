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
                f'Media das notas: {self.media_das_notas()}\n'
                f'Depois de 2010: {self.recentes()}\n')


filme1 = Filme('Matrix', 1999, 8.7)
filme2 = Filme('Parasita', 2019, 8.5)
filme3 = Filme('Interestelar', 2014, 8.6)

catalogo = Catalogo()
catalogo.adc_filme(filme1)
catalogo.adc_filme(filme2)
catalogo.adc_filme(filme3)

print(catalogo)