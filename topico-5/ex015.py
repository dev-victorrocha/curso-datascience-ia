import pandas as pd
df = pd.read_csv('jogos.csv')
media_genero = df.groupby('genero')['nota'].mean
print(media_genero)