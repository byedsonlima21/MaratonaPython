def cargos(dicionario):
    dados = dicionario.copy()
    salario_por_cargo = dict()
    lista_salario = list()
    resultado = []

    for pessoa in dados:
        if pessoa['cargo'] not in salario_por_cargo:
            lista_salario.append(pessoa['salario'])
            salario_por_cargo[pessoa['cargo']] = lista_salario[:]
            lista_salario.clear()
        else:
            salario_por_cargo[pessoa['cargo']].append(pessoa['salario'])

    for k, v in salario_por_cargo.items():
        media = sum(v) / len(v)
        resultado.append(f'{k}: R$ {media:.2f}')

    maximo = max(dados, key=lambda x: x['salario'])

    resultado.append(f"Maior salário: {maximo['nome']} (R$ {maximo['salario']:.2f})")

    return '\n'.join(resultado)


print(cargos([{'nome': 'Léo', 'cargo': 'dev', 'salario': 4500},
    {'nome': 'Marta', 'cargo': 'analista', 'salario': 5200},
    {'nome': 'Caio', 'cargo': 'dev', 'salario': 5000},
    {'nome': 'Rita', 'cargo': 'analista', 'salario': 6100},
    {'nome': 'Edson', 'cargo': 'gerente', 'salario': 7500},
    {'nome': 'Clara', 'cargo': 'suporte', 'salario': 2800},
    {'nome': 'Bruno', 'cargo': 'dev', 'salario': 6200},
    {'nome': 'Sofia', 'cargo': 'gerente', 'salario': 12300},
    {'nome': 'Lucas', 'cargo': 'suporte', 'salario': 3100},
    {'nome': 'Helena', 'cargo': 'analista', 'salario': 5800}]))


'''
dev: R$ 4750.00
analista: R$ 5650.00
Maior salário: Rita (R$ 6100.00)
'''