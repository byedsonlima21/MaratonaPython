#a = sorted([1, 2, 3, 9, 7])
#b = sorted(['Edson', 'José', 'Marcos', 'Antonio', 'Marcelo'])


#for i, j in zip(a, b):
#    print(i, j)


nomes = ['Edson', 'José', 'Marcos', 'Antonio', 'Marcelo']
notas = [7.5, 6.8, 9.7, 7, 6.9]
agrupamento = dict()

for nome, nota in zip(nomes, notas):
    agrupamento[nome] = nota

print(agrupamento)
