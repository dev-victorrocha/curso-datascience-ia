import os
contador_py = contador_csv = maior_tamanho = 0
nome_maior_arquivo = ''
caminho = str(input('Caminho da pasta: '))
arquivos = os.listdir(caminho)

for arquivo in arquivos:
    if os.path.getsize(caminho + '\\' + arquivo) > maior_tamanho:
        maior_tamanho = os.path.getsize(caminho + '\\' + arquivo)
        nome_maior_arquivo = arquivo
    if '.py' in arquivo:
        contador_py += 1
    elif '.csv' in arquivo:
        contador_csv += 1

print(f'A pasta tem {contador_py} arquivos .py')
print(f'A pasta tem {contador_csv} arquivos .csv')
print(f'Nome do maior arquivo: {nome_maior_arquivo}. Tamanho: {maior_tamanho} bytes')