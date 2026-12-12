nomes = ['Ana', 'Beto', 'Carlos', 'Diana']
notas = [8.5, 5.0, 7.0, 9.5]
dados = {nome: 'Aprovado' if nota >= 6 else 'Reprovado' for nome, nota in zip(nomes, notas)} # dict comprehension + expressão ternária
print(dados)
