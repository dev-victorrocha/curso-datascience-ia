import json

dados = {}
nome = str(input('Nome: '))
idade = int(input('Idade: '))
hobby1 = str(input('Hobby 1: '))
hobby2 = str(input('Hobby 2: '))
hobby3 = str(input('Hobby 3: '))
dados['nome'] = nome
dados['idade'] = idade
dados['hobby1'] = hobby1
dados['hobby2'] = hobby2
dados['hobby3'] = hobby3

with open('perfil.json', 'w', encoding='utf-8') as arquivo: # transforma dicionario em json (dump)
    json.dump(dados, arquivo, indent=4, ensure_ascii=False)

with open('perfil.json', 'r', encoding='utf-8') as arquivo: # transforma json em dicionario (load)
    perfil = json.load(arquivo)
    print(perfil)
    print(type(perfil))