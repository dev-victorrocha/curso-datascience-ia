import numpy as np
alturas = np.array([1.80, 1.70, 1.67, 1.65, 1.92])
idades = np.array([17, 17, 16, 18, 17])
print(f'Média das alturas: {alturas.mean():.2f}. Desvio padrão das alturas: {alturas.std():.2f}')
print(f'Idade máxima: {idades.max()}. Idade mínima: {idades.min()}')
print(alturas[idades >= 17])
peso = np.array([70, 60, 60, 58, 80])
imc = peso / (alturas**2)
print(peso, imc)