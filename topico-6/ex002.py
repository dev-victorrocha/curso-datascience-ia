import matplotlib.pyplot as plt

linguagens = ['Python', 'Java', 'JavaScript', 'C#', 'Go']
popularidade = [50, 30, 55, 20, 12]
cores = ('#124E78', "#DADAC8", '#F2BB05', '#D74E09', '#6E0E0A')

fig, axes = plt.subplots(1, 2, figsize=(12, 5))   # 1 linha, 2 colunas
# Gráfico da esquerda
axes[0].barh(linguagens, popularidade, color=cores)
axes[0].set_title('Popularidade das Linguagens de Programação')
axes[0].set_xlabel('Linguagem')
axes[0].set_ylabel('Popularidade')

# Gráfico da direita
axes[1].pie(popularidade, colors=cores, labels=linguagens, startangle=90, explode=(0.05, 0, 0, 0, 0))
axes[1].set_title('Proporção das Linguagens de Programação')

plt.savefig('linguagens.png', dpi=300, bbox_inches='tight')
plt.show()