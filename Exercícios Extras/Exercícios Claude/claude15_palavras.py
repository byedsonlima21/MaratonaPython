def contagem(frase):
    frase_formatada = frase.lower().split()
    palavras = dict()
    palavras_repetidas = []

    for palavra in frase_formatada:
        palavras[palavra] = 1 if palavra not in palavras else palavras[palavra] + 1

    for palavra, valor in palavras.items():
        if valor > 1:
            palavras_repetidas.append(f'{palavra} ({valor})')

    return(f'Mais frequente: {', '.join(palavras_repetidas)}\n'
           f'Palavras diferentes: {len(palavras)}')


print(contagem('ser ou nao ser eis a nao na verdade de nao ser a questao'))