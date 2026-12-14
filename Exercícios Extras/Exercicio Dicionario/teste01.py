import copy

p1 = {'nome': 'Edson', 'sobrenome': 'Lima', 'dados':{'endereço': 'Rua Alfa', 'contato': 9999}}

p2 = copy.deepcopy(p1)

p3 = p1.copy()

p3['dados']['endereço'] = 'Rua Alcatrao'
p3['dados']['contato'] = 1010
p1['nome'] = 'Jose'
p4 = p1.copy()
p4.pop('dados')
p4.popitem()
p4['nome'] = 'Francisco Souza'

print(p1)
print(p2)
print(p3)
print(p4)