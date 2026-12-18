import pandas as pd
df = pd.read_csv('jogos.csv')

# Bloco 1: filtrar jogos baratos E bons
resultado = df[(df['preco'] < 30) & (df['nota'] > 90)] # faltaram os parenteses
print(resultado)
 
# Bloco 2: contar jogos por gênero
contagem = df.groupby('genero')['jogo'].count()
print(contagem)  # o resultado nao é confuso

# Bloco 3: criar coluna com classificação
df['nivel'] = ''
df.loc[df['nota'] >= 90, 'nivel'] = 'Top'  # faltou o .loc, sintaxe mal redigida
print(df)
 
# Bloco 4: ordenar e pegar o top 3
top3 = df.sort_values('nota', ascending=False)
print(top3.head(3))  # precisa colocar o ascending para mostrar as notas em ordem decrescente
