import os
from funcoes import carregar_arquivo, media, linha, mostra_registros
nome_dataset = 'pokemon.csv'

# parte 1 - dados iniciais do dataset
dados_pokemon = carregar_arquivo(nome_dataset) 
linha('=x')
print(f'Nome do dataset: {nome_dataset}')
print(f'Quantidade de registros: {len(dados_pokemon)}')
print(f'Colunas: {dados_pokemon[0].keys()}')
for i in range(0,5):
    print(dados_pokemon[i])
linha('=x')

# parte 2 - dados das colunas Attack e Defense
filtro1 = []
filtro2 = []
filtro3 = []
valores_atk = []
valores_def = []
valores_validos_atk = valores_validos_def = 0

for registro in dados_pokemon:
    try:
        try:
            registro["Attack"] = float(registro["Attack"])
            registro["Defense"] = float(registro["Defense"])
            registro["Sp. Def"] = float(registro['Sp. Def'])
            valores_atk.append(registro["Attack"])
            valores_validos_atk += 1
        except ValueError: # não contabiliza os dados que não são válidos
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
    if registro["Defense"] > 80 and registro["Sp. Def"] > 80:
        filtro2.append([registro["Name"], registro["Defense"], registro["Sp. Def"]])
    if registro['Type 1'] == 'Bug' or registro["Type 2"] == 'Bug' or registro["Attack"] < 76.64:
        filtro3.append([registro["Name"], registro["Attack"]])
print('Dados da coluna Attack')
print(f'Valor máximo: {max(valores_atk)}. Valor mínimo: {min(valores_atk)}. Média aritmética: {media(valores_atk)}. Valores válidos: {valores_validos_atk}')
print('Dados da coluna Defense')
print(f'Valor máximo: {max(valores_def)}. Valor mínimo: {min(valores_def)}. Média aritmética: {media(valores_def)}. Valores válidos: {valores_validos_def}')
linha('=x')

# parte 3 - filtros
print(f'''Filtro 1 - Pokémons com o tipo Fire e Attack maior que 100
Quantidade de registros: {len(filtro1)}
{mostra_registros(filtro1)}''')
linha('=x')
print(f'''Filtro 2 - Pokémons com Defense maior que 80 e Sp. Defense maior que 80
Quantidade de registros: {len(filtro2)}
{mostra_registros(filtro2)}''')
linha('=x')
print(f'''Filtro 3 - Pokémons com tipo Bug ou Attack menor do que a média (76.64)
Quantidade de registros: {len(filtro3)}
{mostra_registros(filtro3)}''')
linha('=x')

# parte 4 - relatório 
caminho = os.path.join(os.path.dirname(__file__), 'arquivo.txt')
with open(caminho, 'w', encoding='utf-8') as arquivo:
    conteudo = (f'Nome do dataset: {nome_dataset}',
                'O dataset reúne as principais estatísticas dos pokémons da primeira geração da franquia de jogos',
                f'O arquivo possui {len(dados_pokemon)} linhas e {len(dados_pokemon[0].keys())} colunas'
                f'Dados da coluna Attack: Valor máximo: {max(valores_atk)}. Valor mínimo: {min(valores_atk)}. Média aritmética: {media(valores_atk)}. Valores válidos: {valores_validos_atk}',
                f'Dados da coluna Defense: Valor máximo: {max(valores_def)}. Valor mínimo: {min(valores_def)}. Média aritmética: {media(valores_def)}. Valores válidos: {valores_validos_def}',
                f'Filtro 1 - Pokémons com o tipo Fire e Attack maior que 100. Quantidade de registros: {len(filtro1)}',
                f'Filtro 2 - Pokémons com Defense maior que 80 e Sp. Defense maior que 80: Quantidade de registros: {len(filtro2)}',
                f'Filtro 3 - Pokémons com tipo Bug ou Attack menor do que a média (76.64): Quantidade de registros: {len(filtro3)}',
                'Analisando o dataset percebi que existem muitos pokémons com attack menor do que a média e que não são necessariamente do tipo inseto, o que pra mim foi inesperado. Também percebi que é muito díficil lidar com dados, mesmo que simples, sem utilizar bibliotecas como Pandas ou Numpy, foi meio estressante.')
    for linha in conteudo:
        arquivo.write(f'{linha}\n')
print('Relatório gerado com sucesso!')