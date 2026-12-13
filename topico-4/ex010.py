import json
agenda = {}

while True:
    print('''1) Adicionar contato (nome e telefone)
2) Listar todos os contatos
3) Buscar contato pelo nome
4) Sair''')
    opcao = int(input('O que você quer fazer? '))
    if opcao == 1:
        nome = str(input('Nome do contato: '))
        telefone = int(input('Número do contato: '))
        agenda[nome] = telefone
    elif opcao == 2:
        with open('agenda.json', 'r', encoding='utf-8') as arquivo: 
            contato = json.load(arquivo)
            print(contato)
    elif opcao == 3:
        pass
    elif opcao == 4:
        print('Obrigado por utilizar o sistema!')
        with open('agenda.json', 'w', encoding='utf-8') as arquivo:
            json.dump(agenda, arquivo, indent=4, ensure_ascii=False)
        break
    else:
        print('Opção inválida.')