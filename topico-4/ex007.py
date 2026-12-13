import csv
dados = [
    ['nome', 'nota1', 'nota2', 'nota3', 'media']
]

with open('notas.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    for registro in leitor:
        media = (float(registro['nota1']) + float(registro['nota2']) + float(registro['nota3']))/3
        media_formatada = f'{media:.2f}'
        dados.append([registro['nome'], registro['nota1'], registro['nota2'], registro['nota3'], media_formatada])

with open('notas_com_media.csv', 'w', encoding='utf-8') as arquivo:
    escritor = csv.writer(arquivo)
    for linha in dados:
        escritor.writerow(linha)