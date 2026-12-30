import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

caminho_pasta = 'C:/Users/Usuario/OneDrive/Área de Trabalho/curso-datascience-ia/topico-8-regressao/regressao linear/'
df = pd.read_csv(caminho_pasta + 'score.csv')
X = df[['Hours']] 
Y = df['Scores']
X_treino, X_teste, Y_treino, Y_teste = train_test_split(X, Y, random_state=42, test_size=0.2)
print(f'Amostras de treino: {len(X_treino)}')
print(f'Amostras de teste: {len(X_teste)}')

modelo_regressao = LinearRegression()
modelo_regressao.fit(X_treino, Y_treino) # modelo aprende com fit()
predicoes = modelo_regressao.predict(X_teste)
df_resultados = pd.DataFrame({'Horas_Estudo_Teste': X_teste['Hours'],
                              'Nota_Real': Y_teste,
                              'Nota_Predita': predicoes.round(2)})
print(df_resultados)

from sklearn.metrics import mean_absolute_error
# Em média, as previsões de nota do nosso modelo estão erradas em X pontos, para mais ou para menos, em relação às notas reais dos alunos
mae = mean_absolute_error(Y_teste, predicoes)
print(f"Erro Absoluto Médio (MAE): {mae:.2f}") 

plt.figure(figsize=(10, 6))
plt.scatter(X_teste, Y_teste, color='blue', label='Dados de Teste Reais', marker='o')
plt.scatter(X_treino, Y_treino, color='lightgrey', label='Dados de Treino', marker='x', alpha=0.7) # Opcional: mostrar dados de treino
plt.plot(X_teste, predicoes, color='red', linewidth=2, label='Linha de Regressão (Modelo)')
plt.xlabel("Horas de Estudo")
plt.ylabel("Pontuação (Nota)")
plt.title("Regressão Linear: Horas de Estudo vs Nota (Teste)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.show()