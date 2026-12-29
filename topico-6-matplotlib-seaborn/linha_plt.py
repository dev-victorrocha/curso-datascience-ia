# GRÁFICO DE LINHA - EVOLUÇÃO DE UMA GRANDEZA AO LONGO DO TEMPO (SÉRIES TEMPORAIS)

import matplotlib.pyplot as plt

meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun']
produto_a = [150, 200, 180, 250, 300, 280]
produto_b = [100, 120, 160, 140, 200, 220]

plt.figure(figsize=(8, 5))
plt.plot(meses, produto_a, color='#2E86C1', marker='o', label='Produto A')
plt.plot(meses, produto_b, color='#E74C3C', marker='s', label='Produto B')

plt.title('Vendas Mensais por Produto', fontsize=14, fontweight='bold')
plt.xlabel('Mês')
plt.ylabel('Unidades Vendidas')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout
plt.show()