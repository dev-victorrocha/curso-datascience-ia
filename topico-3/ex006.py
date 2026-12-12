def limpar_reprovados(lista_notas):
    nova_lista = []
    for nota in lista_notas:
        if nota >= 6:
            nova_lista.append(nota)
    return nova_lista

notas = [5.0, 7.0, 4.5, 9.0, 6.0, 3.0, 8.5]
print(limpar_reprovados(notas))
