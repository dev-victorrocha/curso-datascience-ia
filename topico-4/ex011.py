import json
import csv

def csv_para_json(nome_csv, nome_json='teste'):
    convertido = []
    with open(nome_csv, 'r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        for registro in leitor:
            convertido.append(registro)
    with open(nome_json, 'w', encoding='utf-8') as arquivo:
        json.dump(convertido, arquivo, indent=4, ensure_ascii=False)

csv_para_json('notas.csv', 'notas.json')