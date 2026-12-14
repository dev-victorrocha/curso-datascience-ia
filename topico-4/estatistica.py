def media(lista):
    return sum(lista)/len(lista)

def maior(lista):
    return max(lista)

def menor(lista):
    return min(lista)

def amplitude(lista):
    resultado = maior(lista) - menor(lista)
    return resultado

if __name__ == '__main__':
    lista = [4.5, 7.0, 8.5, 6.0, 9.5, 5.0]
    print(media(lista), maior(lista), menor(lista), amplitude(lista))