import matplotlib.pyplot as plt
plt.figure(figsize=(8, 5))
plt.plot([1, 2, 3], [4, 5, 6])
plt.title('Meu Gráfico')
 
# Salvar como PNG com alta resolução
plt.savefig('meu_grafico.png', dpi=150, bbox_inches='tight')
# dpi - resolução - tela (150) impressão (300)
plt.show()