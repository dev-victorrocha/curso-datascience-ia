import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Aplicar estilo padrão do Seaborn (melhora todos os gráficos)
sns.set_theme(style='whitegrid')   # estilos: darkgrid, whitegrid, dark, white, ticks
dados = pd.DataFrame({
    'Produto': ['A', 'A', 'B', 'B', 'C', 'C'] * 5,
    'Vendas': np.random.randint(50, 300, 30),
    'Região': ['Norte', 'Sul'] * 15
})

'''# Histograma + Curva de Densidade (histplot) *
plt.figure(figsize=(8, 5))
sns.histplot(dados['Vendas'], bins=12, kde=True, color='#8E44AD') # kde = curva de densidade
plt.title('Distribuição das Vendas')
plt.xlabel('Vendas')
plt.show()'''

# Scatter plot com regressão (scatterplot / regplot)
plt.figure(figsize=(8, 5))
sns.scatterplot(data=dados, x='Vendas', y='Vendas',  # substitua pelas suas colunas reais
                hue='Produto', palette='deep', s=80)
plt.title('Relação entre Variáveis')
plt.show()
 
# regplot adiciona uma linha de tendência automaticamente:
# sns.regplot(x='coluna_x', y='coluna_y', data=df)
