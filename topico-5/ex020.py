import pandas as pd

def gera_relatorio(arquivo):
    df = pd.read_csv(arquivo)
    print(f'O arquivo tem {df.shape[0]} linhas e {df.shape[1]} colunas') # linhas e colunas
    df.info() # nomes e tipos das colunas
    df_numerico = df.select_dtypes(include='number')
    print(df_numerico.describe()) # dados das colunas numericas
    df_texto = df.select_dtypes(include='str')
    for coluna in df_texto:
        print(f'Valor mais comum da coluna {coluna}: {df[coluna].mode()[0]}') # moda das colunas de texto
    print(f'Quantidade de valores únicos: \n{df_texto.nunique()}') # quantidade de valores únicos

gera_relatorio('campeonato-brasileiro-cartoes.csv')