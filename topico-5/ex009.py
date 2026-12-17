import pandas as pd

df = pd.read_csv('filmes.csv')
#print(df)
print(df.describe())
nota_media = df['nota_pessoal'].mean()
filme_antigo = df[df['ano'] == df['ano'].min()]['titulo']
print(f'Nota média: {nota_media:.2f}. Filme mais antigo: {filme_antigo}')
moda_generos = df["genero"].mode()[0]
df_filtrado = df[df["genero"] == moda_generos]
print(f'Filmes do genero {moda_generos} presentes no dataset:')
print(df_filtrado)