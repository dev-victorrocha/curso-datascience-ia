import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

# funções para agilizar o pré-processaemento
def mostrar_estatisticas(dataset):
    df = pd.read_csv(dataset)
    print(df.dtypes)
    print(df.shape)
    print('Valores ausentes')
    print(df.isnull().sum())
    print('Valores duplicados')
    print(df.duplicated().sum())
    print(df.describe())

def remover_colunas(dataframe, colunas_para_remover):
    dataframe.drop(columns=colunas_para_remover, inplace=True) 
    return dataframe

def remover_duplicatas(dataframe):
    dataframe.drop_duplicates(inplace=True)
    return dataframe

def preencher_vazios(dataframe, colunas_metodos): # colunas_metodos = [['Coluna 1', 'mediana'], ['Coluna 2', 'moda'], ['Coluna 3', 'media']]
    for coluna in colunas_metodos:
        if coluna[1] == 'mediana':
            dataframe[coluna[0]] = dataframe[coluna[0]].fillna(dataframe[coluna[0]].median())
        elif coluna[1] == 'moda':
            dataframe[coluna[0]] = dataframe[coluna[0]].fillna(dataframe[coluna[0]].mode())
        elif coluna[1] == 'media':
            dataframe[coluna[0]] = dataframe[coluna[0]].fillna(dataframe[coluna[0]].mean())
    return dataframe

def tratar_variaveis_categoricas(dataframe, colunas_label_encoding, colunas_one_hot_enconding):
    if len(colunas_label_encoding) != 0:
        for coluna in colunas_label_encoding:
            dataframe[coluna] = dataframe[coluna].map({'Sim': 1, 'Não': 0})
    if len(colunas_one_hot_enconding) != 0:
        df_transformado = pd.get_dummies(dataframe, columns=colunas_one_hot_enconding)
    return df_transformado

def separar_treino_teste(dataframe, features, target): 
    X = dataframe.loc[:, dataframe[features]] # features (valores de entrada)
    Y = dataframe.loc[:, dataframe[target]] # target (valor que será previsto)
    X_treino, X_teste, Y_treino, Y_teste = train_test_split(X, Y, test_size=0.2, random_state=42) 
    return X_treino, X_teste, Y_treino, Y_teste

def normalizar(dataframe, colunas_para_normalizar):
    normalizador = MinMaxScaler() 
    dataframe[colunas_para_normalizar] = normalizador.fit_transform(dataframe[colunas_para_normalizar])

def salvar_final(dataframe, nome_arquivo):
    dataframe.to_csv(nome_arquivo, index=False) 
    print('Dados prontos para Modelagem!')
