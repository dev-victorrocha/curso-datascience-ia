with open('compras.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write('LISTA DE COMPRAS\n')

while True:
    pergunta = str(input('Adicionar item: ')).lower()
    if pergunta == 'sair':
        break
    with open('compras.txt', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'{pergunta}\n')

with open('compras.txt', 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()
    print(conteudo)