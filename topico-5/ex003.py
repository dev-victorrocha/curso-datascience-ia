import numpy as np
precos = np.array([19.90, 35.50, 42.00, 8.90, 120.00, 55.00])
novos_precos = precos * 0.85
print(novos_precos)
print(novos_precos[novos_precos>30.0])
print(novos_precos.sum())