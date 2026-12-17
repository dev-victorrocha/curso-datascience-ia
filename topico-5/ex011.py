import pandas as pd 
dados = {
    "titulo": ['The Story', 'ETA', 'Let It Happen', 'Revenge', 'Monalisa', 'SWIM', 'Sheperd of Fire', 'Mr. Saxobeat'],
    "artista": ['Yung Lixo', 'NewJeans', 'Tame Impala', 'XXXTentacion', 'Jorge Vercílio', 'BTS', 'Avenged Sevenfold', 'Alexandra Stan'],
    "genero": ['Rap', 'K-pop', 'Eletrônica', 'Rap', 'MPB', 'K-pop', 'Rock', 'Eletrônica'],
    "duracao_seg": [246, 151, 467, 120, 224, 159, 323, 195],
    "favorita": [True, True, False, False, True, False, True, False]
}

df = pd.DataFrame(dados)
print(df)
df['duracao_min'] = df['duracao_seg']/60
print(df)
print(df[df['favorita'] == True][['titulo', 'artista']])