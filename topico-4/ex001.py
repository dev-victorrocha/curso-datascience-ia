with open('frutas.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write('Banana\n')
    arquivo.write('Laranja\n')
    arquivo.write('Romã\n')
    arquivo.write('Pera\n')
    arquivo.write('Uva')

with open('frutas.txt', 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()
    print(conteudo)