def vendedores(listas):
    dados = listas.copy()
    rank_vendedor = dict()
    valor_vendedor = list()
    resultado = list()

    for vendedor in dados:
        if vendedor['vendedor'] not in rank_vendedor:
            valor_vendedor.append(vendedor['valor'])
            rank_vendedor[vendedor['vendedor']] = valor_vendedor[:]
            valor_vendedor.clear()
        else:
            rank_vendedor[vendedor['vendedor']].append(vendedor['valor'])

    for k, v in rank_vendedor.items():
        resultado.append(f'{k}: R$ {sum(v):.2f} (vendas: {len(v)})')

    vendedora_max = max(rank_vendedor, key= lambda x: sum(rank_vendedor[x]))

    resultado.append(f'Maior vendedor: {vendedora_max}')

    return '\n'.join(resultado)

print(vendedores([
    {'vendedor': 'Bia', 'produto': 'notebook', 'valor': 3500},
    {'vendedor': 'Davi', 'produto': 'mouse', 'valor': 80},
    {'vendedor': 'Bia','produto': 'teclado', 'valor': 220},
    {'vendedor': 'Davi', 'produto':'monitor', 'valor': 900},
    {'vendedor': 'Eva', 'produto': 'mouse', 'valor':80}]))