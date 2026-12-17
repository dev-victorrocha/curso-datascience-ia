import pandas as pd
df = pd.read_csv('jogos.csv')
print(f'O arquivo tem {df.shape[0]} jogos') # (linhas, colunas)
print(df.dtypes) # tipos primitivos das colunas
preco_medio = df['preco'].mean()
nota_media = df['nota'].mean()
print(f'O preço médio dos jogos é: {preco_medio:.2f} e a nota média é {nota_media}')
df_filtrado = df.loc[:, ['jogo', 'preco']]
print(df_filtrado.head(3))