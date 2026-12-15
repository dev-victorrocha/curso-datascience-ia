import csv
import os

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

# parte 1 - dados iniciais do dataset
dados_pokemon = carregar_arquivo('pokemon.csv') 
linha('=x')
print('Nome do dataset: pokemon.csv')
print(f'Quantidade de registros: {len(dados_pokemon)}')
print(f'Colunas: {dados_pokemon[0].keys()}')
for i in range(0,5):
    print(dados_pokemon[i])
linha('=x')

# parte 2 - dados das colunas
filtro1 = []

valores_atk = []
valores_def = []
valores_validos_atk = valores_validos_def = 0
for registro in dados_pokemon:
    try:
        try:
            registro["Attack"] = float(registro["Attack"])
            valores_atk.append(registro["Attack"])
            valores_validos_atk += 1
        except ValueError:
            pass
        try:
            registro["Defense"] = float(registro["Defense"])
            valores_def.append(registro['Defense'])
            valores_validos_def += 1
        except ValueError:
            pass
    except:
        pass
    if registro["Type 1"] == 'Fire' or registro["Type 2"] == 'Fire':
        if registro["Attack"] > 100:
            filtro1.append([registro["Name"], registro["Attack"]])
print('Dados da coluna Attack')
print(f'Valor máximo: {max(valores_atk)}. Valor mínimo: {min(valores_atk)}. Média aritmética: {media(valores_atk)}. Valores válidos: {valores_validos_atk}')
print('Dados da coluna Defense')
print(f'Valor máximo: {max(valores_def)}. Valor mínimo: {min(valores_def)}. Média aritmética: {media(valores_def)}. Valores válidos: {valores_validos_def}')
linha('=x')

# parte 3 - filtros
print(f'''Filtro 1 - Pokémons com o tipo Fire a Attack maior que 100
Quantidade de registros: {len(filtro1)}
{mostra_registros(filtro1)}''')
linha('=x')
print(f'''Filtro 1 - Pokémons com o tipo Fire a Attack maior que 100
Quantidade de registros: {len(filtro1)}
{mostra_registros(filtro1)}''')
linha('=x')