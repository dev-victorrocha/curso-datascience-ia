import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

valores = np.random.normal(50, 15, 200)
# histograma 1 (plt)
plt.figure(figsize=(8,5))
plt.hist(valores)
plt.title('Histograma 1 - Matplotlib')
plt.xlabel('Valores')
plt.ylabel('Frequência')
plt.show()

# histograma 2 (sns)
plt.figure(figsize=(8,5))
sns.set_theme(style='dark')
sns.histplot(valores, kde=True)
plt.title('Histograma 2 - Seaborn')
plt.xlabel('Valores')
plt.ylabel('Frequência')
plt.show()

# o histograma 2, alem de ser mais visualmente atraente, também conta com uma curva de densidade, que ajuda a traduzir melhor os dados