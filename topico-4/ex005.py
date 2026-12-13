import csv
dados = [
    ['nome', 'nota1', 'nota2']
]

for i in range(1,4):
    nome = str(input('Nome do aluno: '))
    nota1 = float(input('Primeira nota: '))
    nota2 = float(input('Segunda nota: '))
    dados.append([nome, nota1, nota2])

with open('alunos.csv', 'w', encoding='utf-8', newline='') as arquivo:
    escritor = csv.writer(arquivo)
    for linha in dados:
        escritor.writerow(linha)