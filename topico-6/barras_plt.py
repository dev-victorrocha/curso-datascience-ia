# GRÁFICO DE BARRAS - COMPARAÇÃO ENTRE CATEGORIAS DIFERENTES

import matplotlib.pyplot as plt
linguagens = ['Python', 'JavaScript', 'Java', 'C++', 'Ruby']
popularidade = [35, 25, 20, 12, 8]
cores = ['#3498DB', '#E67E22', '#E74C3C', '#2ECC71', '#9B59B6']

plt.figure(figsize=(8, 5))
plt.bar(linguagens, popularidade, color=cores, edgecolor='white')
# plt.barh(linguagens, popularidade, color=cores) CRIA BARRAS HORIZONTAIS

plt.title('Popularidade de Linguagens de Programação', fontsize=14)
plt.xlabel('Linguagem')
plt.ylabel('Popularidade (%)')
plt.tight_layout()
plt.show()