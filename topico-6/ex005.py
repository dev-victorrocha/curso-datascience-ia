import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

notas_a = np.random.normal(60, 10, 40)
notas_b = np.random.normal(70, 4, 40)
notas_c = np.random.normal(50, 20, 40)
dados = {
    'A': notas_a,
    'B': notas_b,
    'C': notas_c
}
dados_df = pd.DataFrame(dados)
cores = ('#E94F37', '#0CBABA', "#703D6F")

# boxplot seaborn
sns.set_theme(style='whitegrid')
plt.figure(figsize=(8,5))
sns.boxplot(data=dados_df, palette=cores)
plt.title('Comparação entre as notas das turmas', fontsize=14, fontweight='bold')
plt.xlabel('Turmas')
plt.ylabel('Notas')
plt.savefig('notas_turmas.png', dpi=300, bbox_inches='tight')
plt.show()

# a turma C apresenta maior dispersão, a turma que apresenta as maiores notas é a turma B