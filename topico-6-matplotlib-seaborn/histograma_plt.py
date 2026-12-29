# HISTOGRAMA - DISTRIBUIÇÃO DE UMA GRANDEZA EM FAIXAS NUMÉRICAS

import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
idades = np.random.normal(loc=25, scale=5, size=200)

plt.figure(figsize=(8, 5))
plt.hist(idades, bins=15, color='#1ABC9C', edgecolor='white', alpha=0.8) # bins = quantidade de faixas
plt.title('Distribuiçao de Idades dos Usuários', fontsize=14)
plt.xlabel('Idade')
plt.ylabel('Frequência')
plt.tight_layout()
plt.show()