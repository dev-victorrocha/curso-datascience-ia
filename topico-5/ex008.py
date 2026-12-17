import pandas as pd
df = pd.read_csv('jogos.csv')
print(df['genero'].value_counts())           # Minha previsão: quantidade de vezes que cada valor de generos aparece [4, 3, 2, 1, 2, 2]
print(df['nota'].max())                       # Minha previsão: valor maximo de nota - 97
print(df['preco'].min())                  # Minha previsão: menor preco - 17.99
print(df.loc[5, 'jogo'])                      # Minha previsão: linha 5 coluna 'jogo' - Elden Ring
print(df.iloc[0:3, 1:3])                      # Minha previsão: linhas 0 até 2, colunas 1 até 2 - [The Witcher 3,RPG,93 Celeste,Plataforma,91 Hades,Roguelike,93]
print(df[['jogo', 'ano']].tail(3))            # Minha previsão: nome e data de lançamento dos ultimos 3 jogos do dataset [Portal2, 2011 Ori and the Blind Forest, 2015 Shovel Knight 2014]
print(df.describe().loc['mean'])              # Minha previsão: mostrará a média das colunas
