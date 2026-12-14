class Turma:
    def __init__(self):
        self.alunos = []

    def adiciona_aluno(self, aluno):
        self.alunos.append(aluno)

    def melhor_aluno(self):
        return max(self.alunos, key=lambda x: x.media())

    def media_geral(self):
        total = sum(aluno.media() for aluno in self.alunos)
        return total / len(self.alunos)

    def __str__(self):
        melhor = self.melhor_aluno()
        return (f'Melhor aluno: {melhor.nome} ({melhor.media():.1f})\n'
                f'Média da turma: {self.media_geral():.1f}')

class Alunos:
    def __init__(self, nome, notas):
        self.nome = nome
        self.notas = notas


    def media(self):
        return sum(self.notas) / len(self.notas)


a1 = Alunos('Ana', [8, 6, 10])
a2 = Alunos('Bruno', [5, 7, 6])
a3 = Alunos('Carla', [9, 9, 8])

turma = Turma()
turma.adiciona_aluno(a1)
turma.adiciona_aluno(a2)
turma.adiciona_aluno(a3)

print(turma)