import csv

with open('aprovados.csv', 'w', encoding='utf-8') as arquivo:
    arquivo.write('nome,media,situacao\n')
with open('reprovados.csv', 'w', encoding='utf-8') as arquivo:
    arquivo.write('nome,media,situacao\n')

with open('notas_com_media.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    for registro in leitor:
        if float(registro['media']) >= 6:
            with open('aprovados.csv', 'a', encoding='utf-8') as arquivo2:
                linha = f'{registro["nome"]}, {registro["media"]}, aprovado\n'
                arquivo2.write(linha)
        else:
            with open('reprovados.csv', 'a', encoding='utf-8') as arquivo2:
                linha = f'{registro["nome"]}, {registro["media"]}, reprovado\n'
                arquivo2.write(linha)