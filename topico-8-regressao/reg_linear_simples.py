import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error # para avaliar o modelo

caminho_pasta = 'C:/Users/Usuario/OneDrive/Área de Trabalho/curso-datascience-ia/topico-8-regressao/regressao linear/'
df = pd.read_csv(caminho_pasta + 'Student_Performance.csv')

X = df[['Hours Studied']] # features - reg. linear simples só tem 1
Y = df['Performance Index'] # target
X_treino, X_teste, Y_treino, Y_teste = train_test_split(X, Y, random_state=42, test_size=0.2) # separação em treino e teste
print(f'Amostras de treino: {len(X_treino)}')
print(f'Amostras de teste: {len(X_teste)}')

modelo_regressao = LinearRegression() # criação da instancia do modelo
modelo_regressao.fit(X_treino, Y_treino) # modelo treina com fit()
predicoes = modelo_regressao.predict(X_teste) # teste do modelo com predict()
df_resultados = pd.DataFrame({'Horas_Estudo Teste': X_teste['Hours Studied'],
                              'Nota Real': Y_teste,
                              'Nota Prevista': predicoes.round(2)})
mae = mean_absolute_error(Y_teste, predicoes)

print(df_resultados)
print(f'Erro Quadrático Médio: {mae:.2f}')

# gráfico para visualizar os dados
plt.figure(figsize=(10,6))
plt.scatter(X_teste, Y_teste, color='blue', label='Dados Reais de Teste')
plt.plot(X_teste, predicoes, color='red', linewidth=2, label='Linha de Regressão (Modelo)')
plt.title('Valores dos dados X Valores previstos')
plt.xlabel('Horas estudadas')
plt.ylabel('Nota Final')
plt.legend()
plt.grid(True, alpha=0.4, linestyle='--')
plt.tight_layout()
plt.savefig(caminho_pasta + 'grafico_r_linear.png', bbox_inches='tight')
plt.show()

# pq passar um vetor 2D nas features? R - O Sklearn espera que seja passado um dataframe para as features
# como interpretar o MAE? R - Ele mostra quanto, em média, as previsões se afastam da média, não existe um valor universal aceito, mas quanto menor, melhor
# se fossem passadas mais features, o modelo atribuiria um peso a cada feature e aprenderia a ajustar esses pesos, assim se tornando uma regressão linear múltipla. Processo de Backward Elimination serviria para eliminar features que não influenciam na predição final