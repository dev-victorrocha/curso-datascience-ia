import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

caminho_pasta = 'C:/Users/Usuario/OneDrive/Área de Trabalho/curso-datascience-ia/trabalho-2/'
pokemon_df = pd.read_csv(caminho_pasta+'pokemon.csv')

# informações iniciais do dataset
print(pokemon_df.head())
print(pokemon_df.dtypes)
print(pokemon_df.describe())
print(pokemon_df.shape)
print(pokemon_df.info())

# limpeza do dataset
print(pokemon_df.isnull().sum()) # mostra a quantidade de valores nulos de cada coluna
pokemon_df['Type 2'] = pokemon_df['Type 2'].fillna('Monotype') # preenche valores nulos da coluna Type 2, dropna remove linhas/colunas com valores ausentes, fillna preenche, astype converte formato da coluna
pokemon_df = pokemon_df.drop(['index_name'], axis=1) # drop remove linha/coluna

print('Dataset limpo:')
print(pokemon_df.shape)
print(pokemon_df.info())

# análise de dados
filtro1 = pokemon_df[(pokemon_df['Type 2'] == 'Monotype') & (pokemon_df['total_power'] > 100)]
print(f'''FILTRO 1: Pokémons com tipo único e poder total maior que 100.
Quantidade de registros: {filtro1.shape[0]}
{filtro1.head()}''')

filtro2 = pokemon_df[((pokemon_df['Type 1'] == 'Bug') | (pokemon_df['Type 2'] == 'Bug')) | (pokemon_df['Defense'] < 69)]
print(f'''FILTRO 2: Pokémons com tipo Bug ou defesa menor que a média (69).
Quantidade de registros: {filtro2.shape[0]}
{filtro2.head()}''')

filtro3 = pokemon_df[(pokemon_df['HP'] > 200) & (pokemon_df['Legendary'] != True)]
print(f'''FILTRO 3: Pokémons com HP maior que 200 que não sejam lendários.
Quantidade de registros: {filtro3.shape[0]}
{filtro3.head()}''')

# estatisticas
print('10 maiores ataques: ')
print(pokemon_df.sort_values('Attack', ascending=False).head(10))
print('10 menores ataques: ')
print(pokemon_df.sort_values('Attack').head(10))

defesa_por_tipo = pokemon_df.groupby('Type 1')['Defense'].mean()
quantidade_por_tipo = pokemon_df.groupby('Type 1')['Name'].count()

print(f'''Média de Defense por tipo primário:
{defesa_por_tipo}''')
print(f'''Quantidade de pokémon por tipo primário:
{quantidade_por_tipo}''')

relacao_atk_spatk = np.corrcoef([pokemon_df['Attack'], pokemon_df['Sp. Atk']])
desvio_power = np.std(pokemon_df['total_power'])
print(f'''Matriz de correlação entre as colunas Attack e Sp. Atk
{relacao_atk_spatk}''')
print(f'Desvio padrão da coluna total_power: {desvio_power:.2f}')

pokemon_df['total_sp_power'] = pokemon_df['Sp. Atk'] + pokemon_df['Sp. Def']

# criação de gráficos
cores = ('#6890F0', '#A8A878', '#78C850', '#A8B820', '#F85888', '#F08030', '#F8D030', '#B8A038', '#E0C068', '#705898', '#7038F8', '#705848', '#A040A0', '#C03028', '#B8B8D0', '#98D8D8', '#EE99AC', '#A890F0')
sns.set_theme('paper')

# PIZZA - PROPORÇÃO DE LENDÁRIOS
plt.figure(figsize=(8,6))
plt.pie(pokemon_df['Legendary'].value_counts().values, labels=['Não Lendário', 'Lendário'], colors=[cores[0], cores[13]], autopct='%1.1f%%', startangle=90, explode=(0.15, 0), shadow=True, textprops={'color': 'white'})
plt.title('Quantidade de Lendários em relação ao total', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(caminho_pasta + 'graficos/proporcao_lendarios.png', dpi=300, bbox_inches='tight')
plt.show()

# BARRAS - DISTRIBUIÇÃO ENTRE TIPOS
plt.figure(figsize=(12,6))
sns.barplot(x=pokemon_df['Type 1'].value_counts().index, y=pokemon_df['Type 1'].value_counts().values, hue=pokemon_df['Type 1'].value_counts().index, palette=cores, legend=False)
plt.title('Tipos Primários mais comuns', fontsize=14, fontweight='bold')
plt.xlabel('Tipos')
plt.ylabel('Frequência')
plt.tight_layout()
plt.savefig(caminho_pasta + 'graficos/distribuicao_tipos.png', dpi=300, bbox_inches='tight')
plt.show()

# HISTOGRAMA - DISTRIBUIÇÃO DE VALORES DA COLUNA ATTACK
plt.figure(figsize=(12,6))
sns.histplot(pokemon_df['Attack'], kde=True, color=cores[4])
plt.title('Distribuição de valores de Attack', fontsize=14, fontweight='bold')
plt.xlabel('Attack')
plt.ylabel('Frequência')
plt.tight_layout()
plt.savefig(caminho_pasta + 'graficos/distribuicao_atk.png', dpi=300, bbox_inches='tight')
plt.show()

# HEATMAP - COMBINAÇÕES DE TIPOS
combinacoes = pd.crosstab(pokemon_df['Type 1'], pokemon_df['Type 2']) # cria uma matriz de correlação entre colunas
plt.figure(figsize=(10,6))
sns.heatmap(combinacoes, annot=True, square=True, mask=(combinacoes == 0), cmap='viridis') # cmap = paleta, mask = ocultar celulas, square = celulas quadradas, annot = exibe os valores dentro das celulas
plt.title('Combinações de tipos', fontsize=14, fontweight='bold')
plt.xlabel('Tipo primário')
plt.ylabel('Tipo secundário')
plt.xticks(rotation=45) # gira os rotulos do eixo x em 45 graus
plt.tight_layout()
plt.savefig(caminho_pasta + 'graficos/combinacoes_tipos', dpi=300, bbox_inches='tight')
plt.show()
