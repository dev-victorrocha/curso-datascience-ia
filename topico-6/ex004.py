import matplotlib.pyplot as plt
 
meses = ['Jan', 'Fev', 'Mar', 'Abr']
vendas = [100, 150, 130, 120] # faltava um valor na array de vendas
 
plt.plot(meses, vendas)
plt.title('Vendas')
plt.savefig('vendas.png') # savefig() deve ficar na penultima linha do codigo
plt.show() # show() deve ficar no final do codigo