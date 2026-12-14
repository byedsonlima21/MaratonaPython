def compras(valores):
    valor_total = sum(valores.values())
    produto_mais_caro = max(valores, key=valores.get)

    return (f'TOTAL: R$ {valor_total:.2f}\n'
            f'Mais caro: {produto_mais_caro} (R$ {valores[produto_mais_caro]:.2f})')



print(compras({
    'Arroz': 6.507,
    'Feijão': 8.16,
    'Leite': 5.00,
    'Extrato': 2.79,
    'Café': 16.90,
    'Açúcar': 4.49,
    'Óleo': 6.89,
    'Macarrão': 3.75,
    'Sal': 2.10,
    'Farinha de trigo': 5.30,
    'Ovos': 12.50,
    'Manteiga': 9.80,
    'Pão de forma': 7.40,
    'Queijo mussarela': 18.90,
    'Presunto': 11.20,
    'Frango': 19.50,
    'Carne moída': 26.80,
    'Tomate': 6.20,
    'Cebola': 4.90,
    'Batata': 5.60,
    'Banana': 4.30,
    'Sabonete': 2.50,
    'Pasta de dente': 4.99,
    'Papel higiênico': 15.90,
    'Detergente': 2.45
}))
