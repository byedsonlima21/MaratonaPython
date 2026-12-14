def lista(numeros):
    if len(numeros) == 0:
        return 'Lista vazia.'
    else:
        return (f'MAIOR: {max(numeros)}\n'
                f'MENOR: {min(numeros)}')


print(lista([7, 9, 4, 1, 5]))