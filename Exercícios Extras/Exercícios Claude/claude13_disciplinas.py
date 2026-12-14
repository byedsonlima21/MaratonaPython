def disciplinas(notas):
    total = 0
    maior_nota = max(notas, key=notas.get)
    menor_nota = min(notas, key=lambda x: notas[x])

    for nota in notas.values():
        total += nota

    media = total / len(notas)

    return (f'Maior nota: {maior_nota} ({notas[maior_nota]:.2f})\n'
            f'Menor nota: {menor_nota} ({notas[menor_nota]:.2f})\n'
            f'Média: {media:.2f}')


n = disciplinas({'Cálculo': 8.5, 'Lógica': 6.0, 'Programação': 9.5, 'Algoritmos': 7.0})

print(n)