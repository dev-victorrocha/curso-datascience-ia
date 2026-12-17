import pandas as pd
df = pd.read_csv('jogos.csv')

# Linha 1: quer pegar a coluna de nomes dos jogos
print(df['jogo'])
 
# Linha 2: quer as 3 primeiras linhas com nome e nota
print(df.loc[0:2, ['jogo', 'nota']])
 
# Linha 3: quer a última linha com iloc
print(df.iloc[-1])

# Linha 4: quer as colunas 'jogo' e 'preco' usando iloc
print(df.iloc[:, [0, 3]])
