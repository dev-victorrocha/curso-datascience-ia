import json
agenda = {}

while True:
    print('''1) Adicionar contato (nome e telefone)
2) Listar todos os contatos
3) Buscar contato pelo nome
4) Sair''') # menu
    opcao = int(input('O que você deseja fazer? '))

    if opcao == 1:
        nome = str(input('Nome do contato: ')).lower()
        telefone = int(input('Número do contato: '))
        agenda[nome] = telefone
        with open('agenda.json', 'w', encoding='utf-8') as arquivo:
            json.dump(agenda, arquivo, indent=4, ensure_ascii=False) # dump transforma dict em json
    elif opcao == 2:
        with open('agenda.json', 'r', encoding='utf-8') as arquivo:
            contatos = json.load(arquivo) # load transforma json em dict
            print(contatos)
    elif opcao == 3:
        nome = str(input('Nome do contato a ser buscado: ')).lower()
        with open('agenda.json', 'r', encoding='utf-8') as arquivo:
            contatos = json.load(arquivo)
            if nome in contatos.keys():
                print(contatos[nome])
            else:
                print('Contato não encontrado!')
    elif opcao == 4:
        print('Obrigado por usar o programa!')
        break