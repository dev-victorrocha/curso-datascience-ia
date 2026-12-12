turma = {
    'Victor': [0, 0, 0],
    'Hérica': [10, 10, 10],
    'Bernardo': [5, 7.5, 8],
    'Matheus': [6.7, 6.7, 9]
}

for aluno, nota in turma.items():
    media = sum(nota)/len(nota)
    if media >= 6:
        print(f'{aluno} - Média: {media:.2f} - Situação: Aprovado')
    else:
        print(f'{aluno} - Média: {media:.2f} - Situação: Reprovado')
        