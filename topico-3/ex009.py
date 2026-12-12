def estatisticas(numeros):
    soma = sum(numeros)
    quantidade = len(numeros)
    media = soma/quantidade
    return soma, media, quantidade

print(estatisticas([10, 20, 30, 40, 50]))
