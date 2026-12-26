import pandas as pd

caminho_csv = 'C:/Users/Usuario/OneDrive/Área de Trabalho/curso-datascience-ia/trabalho-2/pokemon.csv'
pokemon_df = pd.read_csv(caminho_csv)

# informações iniciais do dataset
# print(pokemon_df.head())
# print(pokemon_df.dtypes)
print(pokemon_df.describe())
print(pokemon_df.shape)
print(pokemon_df.info())

# limpeza do dataset
# print(pokemon_df.isnull().sum()) # mostra a quantidade de valores nulos de cada coluna
pokemon_df['Type 2'] = pokemon_df['Type 2'].fillna('Monotype') # preenche valores nulos da coluna Type 2, dropna remove linhas/colunas com valores ausentes, fillna preenche, astype converte formato da coluna
pokemon_df = pokemon_df.drop(['index_name'], axis=1) # drop remove linha/coluna

print('Dataset limpo:')
print(pokemon_df.shape)
print(pokemon_df.info())

# análise de dados
filtro1 = pokemon_df[(pokemon_df['Type 2'] == 'Monotype') & (pokemon_df['total_power'] > 100)]
#print(f'''FILTRO 1: Pokémons com tipo único e poder total maior que 100.
#Quantidade de registros: {filtro1.shape[0]}
#{filtro1.head()}''')

filtro2 = pokemon_df[((pokemon_df['Type 1'] == 'Bug') | (pokemon_df['Type 2'] == 'Bug')) | (pokemon_df['Defense'] < 69)]
#print(f'''FILTRO 2: Pokémons com tipo Bug ou defesa menor que a média (69).
#Quantidade de registros: {filtro2.shape[0]}
#{filtro2.head()}''')

#filtro3 = pokemon_df[(pokemon_df['HP'] > 200) & (pokemon_df['Legendary'] != True)]
#print(f'''FILTRO 3: Pokémons com HP maior que 200 que não sejam lendários.
#Quantidade de registros: {filtro3.shape[0]}
#{filtro3.head()}''')

print('10 maiores ataques: ')
print(pokemon_df.sort_values('Attack', ascending=False).head(10))
print('10 menores ataques: ')
print(pokemon_df.sort_values('Attack').head(10))

