# subplots - cria varios graficos em uma unica imagem
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(12, 5))   # 1 linha, 2 colunas
 
# Gráfico da esquerda
axes[0].bar(['A', 'B', 'C'], [10, 20, 15], color='#3498DB')
axes[0].set_title('Gráfico de Barras')
axes[0].set_xlabel('Categoria')
axes[0].set_ylabel('Valor')
 
# Gráfico da direita
axes[1].plot([1, 2, 3, 4], [5, 3, 8, 6], color='#E74C3C', marker='o')
axes[1].set_title('Gráfico de Linha')
axes[1].set_xlabel('Tempo')
axes[1].set_ylabel('Valor')
 
plt.tight_layout()   # evita sobreposição
plt.show()
