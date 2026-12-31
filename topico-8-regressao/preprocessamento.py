import pandas as pd

# funções para agilizar o pré-processaemento
def mostrar_estatisticas(dataset):
    df = pd.read_csv(dataset)
    print(df.dtypes)
    print(df.shape)
    print('Valores ausentes:')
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
    from sklearn.model_selection import train_test_split
    X = dataframe.loc[:, dataframe[features]] # features (valores de entrada)
    Y = dataframe.loc[:, dataframe[target]] # target (valor que será previsto)
    X_treino, X_teste, Y_treino, Y_teste = train_test_split(X, Y, test_size=0.2, random_state=42) 
    return X_treino, X_teste, Y_treino, Y_teste

def normalizar(dataframe, colunas_para_normalizar):
    from sklearn.preprocessing import MinMaxScaler
    normalizador = MinMaxScaler() 
    dataframe[colunas_para_normalizar] = normalizador.fit_transform(dataframe[colunas_para_normalizar])
    return dataframe

def salvar_final(dataframe, nome_arquivo):
    dataframe.to_csv(nome_arquivo, index=False) 
    print('Dados prontos para Modelagem!')

def preparar_dados(dataframe, colunas_remover, colunas_metodos_preenchimento, colunas_label_encoding, colunas_one_hot_encoding, features, target, colunas_para_normalizar, nome_arquivo_final):
    dataframe_colunas_removidas = remover_colunas(dataframe, colunas_remover)
    dataframe_duplicatas_removidas = remover_duplicatas(dataframe_colunas_removidas)
    dataframe_vazios_preenchidos = preencher_vazios(dataframe_duplicatas_removidas, colunas_metodos_preenchimento)
    dataframe_categoricas_tratadas = tratar_variaveis_categoricas(dataframe_vazios_preenchidos, colunas_label_encoding, colunas_one_hot_encoding)
    X_treino, X_teste, Y_treino, Y_teste = separar_treino_teste(dataframe_categoricas_tratadas, features, target)
    dataframe_final = normalizar(dataframe_categoricas_tratadas, colunas_para_normalizar)
    salvar_final(dataframe_final, nome_arquivo_final)