from collections import defaultdict


def caixa(entrada):
    lista: defaultdict[str, float] = defaultdict(float)
    contagem: defaultdict[str, int] = defaultdict(int)
    resultado = ''

    for venda in entrada:
        if venda['tipo'] not in lista:
            lista[venda['tipo']] = venda['valor']
            contagem[venda['tipo']] += 1
        else:
            lista[venda['tipo']] += venda['valor']
            contagem[venda['tipo']] += 1

    mais_lucrativo = max(lista, key= lista.get)

    for k, v in lista.items():
        resultado += (f'{k.title()}: R$ {v:.2f} em {contagem[k]} vendas (média: R$ {v/contagem[k]:.2f})\n'
                      f'Maior faturamento: {mais_lucrativo}')


    return resultado


lista_de_compras = caixa([{'item': 'pão francês', 'tipo': 'salgado', 'valor': 1.5},
       {'item': 'bolo', 'tipo': 'doce', 'valor': 18.0},
       {'item': 'coxinha', 'tipo': 'salgado', 'valor': 7.0},
       {'item': 'brigadeiro', 'tipo': 'doce', 'valor': 4.0},
       {'item': 'esfiha', 'tipo': 'salgado', 'valor': 6.5},
       {'item': 'torta', 'tipo': 'doce', 'valor': 20.0}])

print(lista_de_compras)