def calcular_media(notas) -> float:
    return 0.0 if not notas else sum(notas) / len(notas)


media1 = calcular_media([5.7, 9])
print(f'Média: {media1:.2f}')
