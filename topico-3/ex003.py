numeros = [3, 17, 8, 42, 5, 100, 23, 66, 11, 99]
numeros2 = [] 

for numero in numeros: 
    if numero % 2 == 0:
        print(numero)
    if numero > 20:
        numeros2.append(numero)

print(numeros2)
print(f'Soma total = {sum(numeros)}')
