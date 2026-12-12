agenda = {
    'André': 111,
    'Bianca': 222,
    'Carla': 333,
    'Dalyson': 444
}

def adicionar_contato(agenda, nome, telefone):
    agenda[nome] = telefone
    print(f'Número de {nome} adicionado com sucesso!')

def buscar_contato(agenda, nome):
    if nome in agenda.keys():
        print(f'Número de {nome}: {agenda[nome]}')
    else:
        print('Telefone não encontrado!')

def remover_contato(agenda, nome):
    if nome in agenda.keys():
        del agenda[nome]
        print(f'Número de {nome} removido com sucesso!')
    else:
        print('Número não encontrado!')

def listar_contatos(agenda):
    print(sorted(agenda.keys()))
