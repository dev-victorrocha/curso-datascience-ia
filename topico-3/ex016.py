resultado = [i*3 for i in range(1,11)] # list comprehension
print(resultado)

palavras = ['sol', 'lua', 'estrela', 'planeta']
grandes = [p for p in palavras if len(p) > 3]
print(grandes)

numeros = [1, -5, 3, -8, 0, 7, -2]
positivos = [n for n in numeros if n > 0]
print(positivos)
