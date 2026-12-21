from time import sleep

perguntas = [
    {
        'Pergunta': 'Quanto é 2+2?',
        'Opções': ['1', '3', '4', '5'],
        'Resposta': '4',
    },
    {
        'Pergunta': 'Quanto é 5*5?',
        'Opções': ['25', '55', '10', '51'],
        'Resposta': '25',
    },
    {
        'Pergunta': 'Quanto é 10/2?',
        'Opções': ['4', '5', '2', '1'],
        'Resposta': '5',
    },
]


contador = 0
for i in perguntas:

    print(f'Pergunta: {i['Pergunta']}')
    print(f'\nOpções: ', end='\n')
    for num, opcao in enumerate(i['Opções']):
        print(f'{num + 1}) {opcao}')
    resposta = str(input('\nResposta: '))

    sleep(0.7)
    if resposta == i['Resposta']:
        print(f'Você acertou!\n')
        contador += 1

    else:
        print('Você errou!\n')

print(f'Você acertou {contador} questões')