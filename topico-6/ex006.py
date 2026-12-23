import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

dados = pd.DataFrame({
    'idades': np.random.normal(30, 5, 500),
    'overral': np.random.normal(76, 5, 500)
})
cores = ('#000000', '#92DCE5', '#EEE5E9', '#D64933')
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
plt.suptitle('Pés de Pano FC', fontsize=16, fontweight='bold')

# PIZZA - distribuição dos jogadores entre as posições
posicoes = ['Goleiro', 'Defensor', 'Meia', 'Atacante']
quantidade_posicoes = [50, 150, 400, 300]
axes[0, 0].pie(quantidade_posicoes, labels=posicoes, startangle=90, colors=cores)
axes[0, 0].set_title('Distribuição das posições')

# HISTOGRAMA - distribuição de jogadores por idade
sns.histplot(dados['idades'], ax=axes[0, 1], color=cores[3], kde=True)
axes[0, 1].set_title('Distribuição dos jogadores por idade')
axes[0, 1].set_xlabel('Idades')
axes[0, 1].set_ylabel('Quantidade de Jogadores')

# BOXPLOT - overall dos jogadores no FIFA
sns.boxplot(dados['overral'], ax=axes[1, 0], color=cores[1])
axes[1, 0].set_title('Boxplot do Overral no FIFA')
axes[1, 0].set_ylabel('Overral')

# REGPLOT - relação entre overral e idade com linha de regressão
sns.regplot(x=dados['idades'], y=dados['overral'], data=dados, ax = axes[1, 1], scatter_kws={'color': cores[0], 's': 20, 'alpha': 0.6}, line_kws={'color': cores[3]})
axes[1, 1].set_title('Relação entre Idade e Overral')
axes[1, 1].set_xlabel('Idades')
axes[1, 1].set_ylabel('Overral')

plt.tight_layout()
plt.savefig('pes_de_pano_stats.png', dpi=300, bbox_inches='tight')
plt.show()