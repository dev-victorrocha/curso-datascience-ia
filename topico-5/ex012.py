import pandas as pd
df = pd.read_csv('campeonato-brasileiro-cartoes.csv')
print(f'O dataset tem {df.shape[0]} linhas e {df.shape[1]} colunas')
print(df.info())
print(df.describe())
df_filtrado = df[['posicao', 'minuto', 'cartao']]
print(df_filtrado.head(3))