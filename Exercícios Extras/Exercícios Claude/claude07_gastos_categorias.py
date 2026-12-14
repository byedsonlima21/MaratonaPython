
def gastos_por_categoria(lista):
    valor_transporte = valor_alimentacao = valor_lazer = 0.00
    analise = []
    resultados = dict()

    for i in lista:
        if i['categoria'] == 'transporte':
            valor_transporte += i['valor']

        elif i['categoria'] == 'alimentação':
            valor_alimentacao += i['valor']

        elif i['categoria'] == 'lazer':
            valor_lazer += i['valor']

    resultados['Transporte'] = valor_transporte
    resultados['Alimentação'] = valor_alimentacao
    resultados['Lazer'] = valor_lazer

    categoria_mais_cara = max(resultados, key=lambda res: resultados[res])

    for i, k in resultados.items():
        analise.append(f'{i}: R${k:.2f}')

    analise.append(f'Maior gasto: {categoria_mais_cara}')

    return f'\n'.join(analise)


lista_A = gastos_por_categoria(
[{'item': 'ônibus', 'categoria': 'transporte', 'valor': 4.5},
{'item': 'lanche', 'categoria': 'alimentação', 'valor': 12}, {'item':
'ônibus', 'categoria': 'transporte', 'valor': 4.5}, {'item': 'mercado',
'categoria': 'alimentação', 'valor': 80}, {'item': 'cinema', 'categoria':
'lazer', 'valor': 30}])

print(lista_A)