info1 = {
    'nome': 'Notebook', 
    'preco': 3500.00
    }

info2 = {
    'marca': 'TechBrand', 
    'estoque': 15
    }

produto = {
    **info1, **info2
}

produto['preco'] = 3200.0
print(produto)
