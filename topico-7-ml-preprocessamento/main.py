import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

caminho_pasta = 'C:/Users/Usuario/OneDrive/Área de Trabalho/curso-datascience-ia/topico-7-ml-preprocessamento/'
df = pd.read_csv(caminho_pasta + 'game_dataset.csv')

# estatisticas iniciais
print(df.dtypes)
print(df.shape)
print('Valores ausentes')
print(df.isnull().sum())
print('Valores duplicados')
print(df.duplicated().sum())
print(df.describe())

# tratamento do dataset
colunas_inuteis = ['Nome do Jogo']
df.drop(columns=colunas_inuteis, inplace=True) # remove colunas inuteis
df.drop_duplicates(inplace=True) # remove colunas duplicadas
df['Classificação de Usuários'] = df['Classificação de Usuários'].fillna(df['Classificação de Usuários'].median())
df['Idade Recomendada'] = df['Idade Recomendada'].fillna(df['Idade Recomendada'].median())
# preenchimento com mediana (valores ausentes) por conta dos outliers

print(df.shape)
print(df.isnull().sum())

# tratamento de variaveis categoricas
# label encoding - transforma sim = 1 e não = 0
df['Lançamento no Brasil'] = df['Lançamento no Brasil'].map({'Sim': 1, 'Não': 0})
# one hot encoding - transforma uma coluna em várias com 0 e 1. Genero: {Ação, RPG} vira Genero_Acao, Genero_RPG, ...
df_transformado = pd.get_dummies(df, columns=['Gênero', 'Plataforma'])

# separação treino - teste 
# fazer separação dos dados antes da normalização. Se for feita depois, pode comprometer a integridade dos dados (vazamento de dados)
X = df_transformado.iloc[:, 0:5] # features (valores de entrada)
Y = df_transformado.iloc[:, -1] # target (valor que será previsto)

X_treino, X_teste, Y_treino, Y_teste = train_test_split(X, Y, test_size=0.2, random_state=42) # divide os dados em treino e teste
# random_state=42 serve para gerar uma seed que torna a aleatoriedade reproduzivel
print(f'Dados de treino: {len(X_treino)} amostras')
print(f'Dados de teste: {len(X_teste)} amostras')

# normalização dos dados (para o modelo não dar muito peso a uma coluna)
normalizador = MinMaxScaler() # coloca tudo entre 0 e 1
colunas_para_normalizar = ['Vendas Globais', 'Preço']
df_transformado[colunas_para_normalizar] = normalizador.fit_transform(df_transformado[colunas_para_normalizar])

print(df_transformado[colunas_para_normalizar].describe())

df_transformado.to_csv(caminho_pasta + 'dados_jogos_prontos.csv', index=False) # salva arquivo final
print('Dados prontos para Modelagem!')