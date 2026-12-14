def nota_media(nomes):
 ## [{'nome': 'Ana', 'notas': [8, 6, 10]}, {'nome': 'Bruno', 'notas':[5, 7, 6]}])
    resultados = []

    for i in nomes:
        media = sum(i['notas']) / len(i['notas'])
        status = 'aprovado' if media >= 7 else 'reprovado'
        resultados.append(f'{i['nome']} - Média: {media} ({status})')

    return '\n'.join(resultados)

print(nota_media([{'nome': 'Ana', 'notas': [8, 6, 10]}, {'nome': 'Bruno', 'notas':[5, 7, 6]}]))