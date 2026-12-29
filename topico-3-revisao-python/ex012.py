frase = 'a rata roeu a roupa do rei de roma'
contador = {}
palavras = frase.split()
for palavra in palavras:
    if palavra in contador:
        contador[palavra] += 1
    else:
        contador[palavra] = 1

print(contador)
