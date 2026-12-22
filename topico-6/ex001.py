import matplotlib.pyplot as plt # importa a biblioteca
 
x = [1, 2, 3, 4, 5] # valores do eixo x
y = [2, 4, 6, 8, 10] # valores do eixo y
 
plt.figure(figsize=(8, 5)) # cria a janela
plt.plot(x, y, color='green', marker='o', linestyle='--', label='Dados') # cria o grafico de linha
plt.title('Teste', fontsize=14) # titulo
plt.xlabel('Eixo X') # legenda x e y
plt.ylabel('Eixo Y')
plt.legend(loc='upper left') # local da legenda
plt.grid(True, alpha=0.3) # ativa o grid
plt.savefig('teste.png', dpi=150, bbox_inches='tight') # salva
plt.show()
