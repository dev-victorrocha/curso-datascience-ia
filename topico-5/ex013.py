import pandas as pd
df = pd.read_csv('jogos.csv')
print(f'Há {len(df[df["ano"] >= 2017])} jogos lançados de 2017 em diante.')
exclusivos = df[(df['plataforma'] == 'PC') & (df['preco'] < 30)]
print(exclusivos)
nao_rpg = df[df['genero'] != 'RPG']
print(nao_rpg)
filtro = df[(df['ano'] <= 2018) & (df['ano'] >=2015) & (df['nota'] > 90)]
print(filtro)