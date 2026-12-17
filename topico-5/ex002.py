import numpy as np
notas = np.array([7.5, 6.0, 8.5, 7.0])
print(f'Média do aluno: {notas.mean():.2f}')
print(f'Maior nota: {notas.max()}. Menor nota: {notas.min()}')
print(f'O aluno tirou uma nota acima da própria média anual em {len(notas[notas>notas.mean()])} bimestres')
notas_arredondadas = np.round(notas)
print(f'Notas arredondadas: {notas_arredondadas}')