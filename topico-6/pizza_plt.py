# GRÁFICO DE PIZZA - PROPORÇÕES EM RELAÇÃO A UM TOTAL (USAR COM POUCAS CATEGORIAS)
# SE TIVER MAIS DE 6 CATEGORIAS USE UM CÓDIGO DE BARRAS

import matplotlib.pyplot as plt
categorias = ['Alimentação', 'Transporte', 'Lazer', 'Educação', 'Outros']
gastos = [1200, 600, 400, 300, 500]
cores = ['#3498DB', '#E74C3C', '#2ECC71', '#F39C12', '#9B59B6']

plt.figure(figsize=(7, 7))
plt.pie(
    gastos, 
    labels=categorias,
    colors=cores,
    autopct='%1.1f%%', # mostra porcentagens com uma casa decimal
    startangle=90, # começa do topo
    explode=(0.05, 0, 0, 0, 0) # destaca a primeira fatia (sentido anti-horario)
)
plt.title('Distribuição de Gastos Mensais', fontsize=14)
plt.tight_layout()
plt.show()