from collections import defaultdict

def notas(entrada):
    boletim_notas: defaultdict[str, float] = defaultdict(float)
    contagem_notas: defaultdict[str, int] = defaultdict(int)
    maiores_notas = {}
    resultado = ''


    for i in entrada:
        if i['materia'] not in boletim_notas:
           boletim_notas[i['materia']] = i['nota']
           contagem_notas[i['materia']] += 1
        else:
            boletim_notas[i['materia']] += i['nota']
            contagem_notas[i['materia']] += 1

    for nota in entrada:
        if nota['materia'] not in maiores_notas:
            maiores_notas[nota['materia']] = nota
        else:
            if nota['nota'] > maiores_notas[nota['materia']]['nota']:
                maiores_notas[nota['materia']] = nota

    # ORGANIZANDO O OUTPUT
    for chave, valor in boletim_notas.items():
        resultado += f'{chave}: média {valor/contagem_notas[chave]:.1f}, melhor nota: {maiores_notas[chave]['aluno']} ({maiores_notas[chave]['nota']:.1f})\n'


    return resultado

boletim = notas([
    {'aluno': 'Ana', 'materia': 'lógica', 'nota': 9.0},
    {'aluno': 'Bruno', 'materia': 'lógica', 'nota': 7.0},
    {'aluno': 'Ana', 'materia': 'cálculo', 'nota': 6.0},
    {'aluno': 'Carla', 'materia': 'cálculo', 'nota': 8.0},
    {'aluno': 'Bruno', 'materia': 'cálculo', 'nota': 7.0},
    {'aluno': 'Carla', 'materia': 'lógica', 'nota': 8.5}
])

print(boletim)