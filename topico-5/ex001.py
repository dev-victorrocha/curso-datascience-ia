import numpy as np # importa biblioteca numpy
a = np.arange(1, 11) # cria uma array 'a' com os numeros entre 1 e 10
print(a) # mostra 'a' na tela
print(a.shape) # mostra as dimensões de 'a', como uma matriz
print(a[::2]) # faz um fatiamento da array, mostrando apenas os valores de 2 em 2
print(a[::-1]) # faz um fatiamento da array, mostrando os dados começando do último
print(a.sum()) # mostra a soma dos elementos da array
print(a.mean()) # mostra a media dos elementos da array
print(a[a > 5]) # mostra apenas os valores da array que são maiores do que 5
print(a[a % 3 == 0]) # mostra apenas os valores da array que são múltiplos de 3
