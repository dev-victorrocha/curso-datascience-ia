'''lista = [1, 2, 3]
lista[0] = 99
print(lista)

tupla = (1, 2, 3)
tupla[0] = 99
print(tupla)
o segundo trecho gera erro pq tuplas sao imutaveis'''

lista = [1, 2, 3]
lista[0] = 99
print(lista)

tupla = (1, 2, 3)
tupla = list(tupla)
tupla[0] = 99
tupla = tuple(tupla)
print(tupla)
