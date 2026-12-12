frases = [
    'Python é incrível',
    'eu adoro programar',
    'estruturas de dados são importantes',
    'listas e dicionários facilitam tudo'
]

numero_palavras = [len(frase.split()) for frase in frases]
print(numero_palavras)
frases_filtradas = [frase for frase in frases if 'de' in frase.split()]
print(frases_filtradas)
frases_maiusculas = [frase.upper() for frase in frases]
print(frases_maiusculas)