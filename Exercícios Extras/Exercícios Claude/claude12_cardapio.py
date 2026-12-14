def menu(cardapio):
    total = 0
    cont = 0
    mais_barato = min(cardapio, key=cardapio.get)

    for prato in cardapio:
        total += cardapio[prato]

    media = total / len(cardapio)
    
    for prato in cardapio:
        if cardapio[prato] > media:
            cont += 1

    return (f'Mais barato: {mais_barato.capitalize()} (R$ {cardapio[mais_barato]:.2f})\n'
            f'Média de preço: R$ {media:.2f}\n'
            f'Acima da média: {cont} pratos')

menu1 = menu({'pizza': 42.0, 'salada': 18.0, 'suco': 9.0, 'lasanha': 36.0})
print(menu1)