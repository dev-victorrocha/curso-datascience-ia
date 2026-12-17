import pandas as pd
df = pd.read_csv('jogos.csv')
df_ordenado_preco = df.sort_values('preco', ascending=False)
print(df_ordenado_preco.head(5))
df_ordenado_idade = df.sort_values('ano')
print(df_ordenado_idade.head(3))
df_ordenado_genero = df.sort_values('genero')
print(df_ordenado_genero.sort_values('nota', ascending=False))
df['custo_beneficio'] = df['nota']/df['preco']
df_ordenado_notas = df.sort_values('custo_beneficio', ascending=False)
print(df_ordenado_notas.head(5))