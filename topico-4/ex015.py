import csv

try:
    with open('notas.csv', 'r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        for registro in leitor:
            try:
                media = (float(registro['nota1']) + float(registro['nota2']) + float(registro['nota3']))/3
                print(f'Média de {registro["nome"]}: {media:.2f}')
            except ValueError:
                print(f'Notas de {registro["nome"]} devem ser digitadas como números, não como palavras...')
except FileNotFoundError:
    print('O arquivo não foi encontrado!')