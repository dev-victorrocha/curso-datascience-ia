contato = {
    'nome': 'Hérica',
    'telefone': 32998821028,
    'email': 'herkinhalinda@gmail.com',
    'cidade': 'Mercês'
}

contato['instagram'] = '@hml.py'
del contato['telefone']
if 'email' in contato:
    print('A chave email existe!')
else:
    print('A chave email não existe!')

print(contato.items())
