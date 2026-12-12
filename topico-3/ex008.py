produtos = [
    ('Caderno', 12.0),
    ('Lápis', 4.5),
    ('PS5', 5000.0)
]
maior_preco_nome = ''
maior_preco = 0

for produto in produtos:
    nome, preco = produto
    print(f'{nome}: R${preco:.2f}')
    if preco > maior_preco:
        maior_preco_nome = nome

print(f'Produto com o maior preço: {maior_preco_nome}')
