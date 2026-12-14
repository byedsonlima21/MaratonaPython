def contagem(frase):
    frase_formatada = frase.lower().split()
    letras = dict()

    for palavra in frase_formatada:
        for letra in palavra:
            if letra not in letras:
                letras[letra] = 1
            else:
                letras[letra] += 1

    letra_mais_aparece = max(letras, key=lambda x: letras[x])

    return (f'Mais frequente: {letra_mais_aparece} ({letras[letra_mais_aparece]})\n'
            f'Letras diferentes: {len(letras)}')

print(contagem('banana de bananeira'))