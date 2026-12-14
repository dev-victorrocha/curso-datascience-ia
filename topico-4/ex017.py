import random
import string

def gerar_senha(tamanho):
    senha = ''
    opcoes = string.ascii_letters + string.digits
    caracteres = random.choices(opcoes, k=tamanho)
    for c in caracteres:
        senha += c
    return senha
