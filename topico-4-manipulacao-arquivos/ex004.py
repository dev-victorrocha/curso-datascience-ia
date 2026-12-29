palavras = 0
nome = 'teste.txt'

with open(nome, 'r', encoding='utf-8') as arquivo:
    linhas = arquivo.readlines()

for linha in linhas:
    palavras += len(linha.strip())

print(f'O arquivo {nome} tem {len(linhas)} linhas e {palavras} palavras')