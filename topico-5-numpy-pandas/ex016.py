import pandas as pd
df = pd.read_csv('jogos.csv')

# Bloco A - jogos que tem o preço maximo - registro de Elden Ring
print(df[df['preco'] == df['preco'].max()]['jogo'])
 
# Bloco B - quantidade de jogos por plataforma
print(df.groupby('plataforma')['jogo'].count())
 
# Bloco C - nome, preco e desconto dos jogos cujo preço com desconto for menor que 30 reais
df['desconto'] = df['preco'] * 0.8
print(df[df['desconto'] < 30][['jogo', 'preco', 'desconto']])
 
# Bloco D - media e quantidade de precos por genero, media em ordem decrescente
print(df.groupby('genero')['preco'].agg(['mean', 'count']).sort_values('mean', ascending=False))
