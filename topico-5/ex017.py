import pandas as pd
df = pd.read_csv('jogos.csv')
df['decada'] = '2010s'
df.loc[df['ano'] - 2000 >= 10, 'decada'] = '2010s'
df.loc[df['ano'] - 2000 >= 20, 'decada'] = '2020s'

df['faixa_preco'] = 'Barato'
df.loc[(df['preco'] > 30) & (df['preco'] <= 60), 'faixa_preco'] = 'Mediano'
df.loc[df['preco'] > 60, 'faixa_preco'] = 'Caro'

estatisticas_faixa_preco = df.groupby('faixa_preco')['nota'].agg(['count', 'mean'])
print(estatisticas_faixa_preco)
print(df)