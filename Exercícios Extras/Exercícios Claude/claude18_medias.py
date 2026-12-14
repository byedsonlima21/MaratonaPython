def alunos(lista):
    dados = lista.copy()
    cont = 0
    resultado = []

    for k, v in dados.items():
        media = sum(v) / len(v)
        resultado.append(f'{k}: {media:.2f}')
        if media >= 7:
            cont += 1

    maior_media = max(dados, key=lambda x: (sum (dados[x]) / len(dados[x])))

    return (f'Melhor media: {maior_media} ({sum(dados[maior_media])/len(dados[maior_media]):.1f})\n'
            f'Aprovados: {cont}')

print(alunos({'Ana': [8, 6, 10], 'Bruno': [5, 7, 6], 'Carla': [9, 9, 8]}))