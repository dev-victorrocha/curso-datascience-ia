import pandas as pd
df = pd.read_csv('filmes.csv')
print(f'''Dados básicos
{df.shape}
{df.info()}
{df.describe()}''')

notas_altas = df[df['nota_pessoal'] > 9.0]
filmes_antigos = df[df['ano'] <= 2010]

df_ordenado_notas = df.sort_values('nota_pessoal', ascending= False)
df_ordenado_lancamento = df.sort_values('ano')

media_nota_genero = df.groupby('genero')['nota_pessoal'].mean() # media de nota por genero
ultimo_filme_genero = df.groupby('genero')['ano'].max() # ano de lançamento mais recente de cada genero

df['pontos_acima_media'] = df['nota_pessoal'] - df['nota_pessoal'].mean()
df['decada'] = '1990s'
df.loc[df['ano'] - 2000 < 0, 'decada'] = '1990s'
df.loc[(df['ano'] - 2000 >= 0) & (df['ano'] - 2000 < 10), 'decada'] = '2000s'
df.loc[(df['ano'] - 2000 >= 10) & (df['ano'] - 2000 < 20), 'decada'] = '2010s'
df.loc[(df['ano'] - 2000 >= 20) & (df['ano'] - 2000 <= 30), 'decada'] = '2020s'
print(df)