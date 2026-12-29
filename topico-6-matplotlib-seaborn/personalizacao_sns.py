import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Aplicar estilo padrão do Seaborn (melhora todos os gráficos)
'''sns.set_theme(style='whitegrid')   # estilos: darkgrid, whitegrid, dark, white, ticks'''
dados = pd.DataFrame({
    'Produto': ['A', 'A', 'B', 'B', 'C', 'C'] * 5,
    'Vendas': np.random.randint(50, 300, 30),
    'Região': ['Norte', 'Sul'] * 15
})

# Histograma + Curva de Densidade (histplot) 
'''
plt.figure(figsize=(8, 5))
sns.histplot(dados['Vendas'], bins=12, kde=True, color='#8E44AD') # kde = curva de densidade
plt.title('Distribuição das Vendas')
plt.xlabel('Vendas')
plt.show()'''

# Scatter plot com regressão (scatterplot / regplot)
'''plt.figure(figsize=(8, 5))
sns.scatterplot(data=dados, x='Vendas', y='Vendas',  # substitua pelas suas colunas reais
                hue='Produto', palette='deep', s=80)
plt.title('Relação entre Variáveis')
plt.show()
# regplot adiciona uma linha de tendência automaticamente:
# sns.regplot(x='coluna_x', y='coluna_y', data=df)'''

# Countplot contagem de categorias
'''plt.figure(figsize=(8, 5))
sns.countplot(data=dados, x='Produto', hue='Região', palette='Set2')
plt.title('Quantidade de Registros por Produto e Região')
plt.show()'''

# Heatmap – mapa de calor
'''# Heatmap de correlação (só funciona com colunas numéricas)
correlacao = dados[['Vendas']].corr()   # no seu dataset, use várias colunas numéricas
 
plt.figure(figsize=(8, 6))
sns.heatmap(correlacao, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Mapa de Correlação')
plt.tight_layout()
plt.show()'''
