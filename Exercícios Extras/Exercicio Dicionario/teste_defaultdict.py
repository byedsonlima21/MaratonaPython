from collections import defaultdict
import json


with open('nomes.txt', 'r') as arquivo:
    nomes = [n.strip() for n in arquivo.readlines()]

nomes_organizados = defaultdict(list)

for nome in nomes:
    inicial = nome[0]
    nomes_organizados[inicial].append(nome)

print(json.dumps(nomes_organizados, indent=2))