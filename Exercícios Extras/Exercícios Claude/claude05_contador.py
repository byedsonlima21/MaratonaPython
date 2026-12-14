def contador(frase):
    frase_formatada = frase.lower().split()
    cont = dict()

    for i in frase_formatada:
        if i not in cont:
            cont[i] = 1
        else:
            cont[i] += 1

    palavras_ordenadas = sorted(cont, key=cont.get, reverse=True)

    resultado = [f'{palavra}: {cont[palavra]}' for palavra in palavras_ordenadas]
    return ', '.join(resultado)


print(contador(f'o gato rasgou a roupa do rei de roma e o gato correu \n'
         f'mas o rei de roma correu tambem'))