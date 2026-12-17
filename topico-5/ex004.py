import numpy as np
 
# Objetivo: criar um array de temperaturas e analisar
temperaturas = np.array([22, 25, 19, 30, 28, 21]) # elementos de uma array devem ter o mesmo tipo, e um dos elementos era uma string
 
media = temperaturas.mean() # é mais fácil apenas chamar o método .mean()
print(f'Média: {media:.2f}') # prefiro usar printf
 
acima_media = temperaturas[temperaturas > media]
print("Acima da média:", acima_media)
 
# Converter Celsius para Fahrenheit
fahrenheit = temperaturas * 9/5 + 32
print("Em Fahrenheit:", fahrenheit)
