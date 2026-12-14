
def aprovacao(notas):
    if len(notas) == 0:
        return 'Lista vazia.'

    notas_aprovadas = [nota for nota in notas if nota >= 7]
    return f'{notas_aprovadas} e {len(notas_aprovadas)} aprovados'

print(aprovacao([2, 6.9, 7, 9, 7, 7.1, 6.9]))