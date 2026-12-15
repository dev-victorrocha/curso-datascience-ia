import os
import csv

def carregar_arquivo(nome_arquivo): # carregar csv
    caminho = os.path.join(os.path.dirname(__file__), nome_arquivo)
    dados = []
    with open(caminho, 'r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        for registro in leitor:
            dados.append(registro)
    return dados

def media(lista):
    resultado = sum(lista)/len(lista)
    return(f'{resultado:.2f}')

def linha(simbolo, tamanho=113):
    print(simbolo*tamanho)

def mostra_registros(lista):
    nova_lista = []
    if len(lista) < 10:
        for registro in lista:
            nova_lista.append(registro)
    else:
        for i in range(0, 10):
            nova_lista.append(lista[i])
    return nova_lista