import numpy as np
def mostra_estatisticas(resultados):
    print(f'Resultados dos {len(resultados)} lançamentos')
    media = resultados.mean() 
    desvio = resultados.std()
    values, counts = np.unique(resultados, return_counts=True)
    print(f'Média: {media:.2f}. Desvio padrão {desvio:.2f}')
    print(f'Valores das amostras: {values}. Quantidade de ocorrências de cada valor: {counts}')

resultados_2 = np.array(np.random.randint(1, 7, size=10))
mostra_estatisticas(resultados_2)
resultados_3 = np.array(np.random.randint(1, 7, size=100))
mostra_estatisticas(resultados_3)
resultados_4 = np.array(np.random.randint(1, 7, size=1000))
mostra_estatisticas(resultados_4)
resultados_5 = np.array(np.random.randint(1, 7, size=100000))
mostra_estatisticas(resultados_5)
# a média primeiramente desvia, mas conforme o número de lançamentos aumenta, ela converge para 3,5 novamente - LEI DOS GRANDES NÚMEROS