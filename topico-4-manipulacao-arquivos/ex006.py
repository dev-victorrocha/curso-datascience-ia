import csv

with open('notas.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    for registro in leitor:
        media = (float(registro['nota1']) + float(registro['nota2']) + float(registro['nota3']))/3
        if media >= 6:
            print(f'{registro["nome"]} - Média: {media:.2f} - Aprovado')
        else:
            print(f'{registro["nome"]} - Média: {media:.2f} - Reprovado')