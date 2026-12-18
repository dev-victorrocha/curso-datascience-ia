import pandas as pd

def gera_relatorio(arquivo):
    df = pd.read_csv(arquivo)
    print(f'O arquivo tem {df.shape[0]} linhas e {df.shape[1]} colunas') # linhas e colunas
    print(df.info()) # tipos das colunas

gera_relatorio('filmes.csv')