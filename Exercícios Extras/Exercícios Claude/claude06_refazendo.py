
def nota_media():
    situacao = []
    turma = []
    alunos = dict()
    notas = []

    for i in range(1):
        alunos.clear()
        alunos['nome'] = input('Nome: ')
        notas.clear()

        for v in range(3):
            notas.append(float(input('Nota: ')))

        alunos['notas'] = notas.copy()
        turma.append(alunos.copy())

    for aluno in turma:
        media = sum(aluno['notas']) / len(aluno['notas'])
        aluno['media'] = media
        aluno['resultado'] = 'aprovado' if media >= 7 else 'reprovado'

        situacao.append(f'{aluno["nome"]}: {aluno['media']:.2f} ({aluno["resultado"]})')

    return '\n'.join(situacao)

aluno1 = nota_media()
aluno2 = nota_media()
print(aluno1)
print(aluno2)