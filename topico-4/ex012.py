while True:
    try:
        numero = float(input('Digite um número: '))
        print(f'O dobro de {numero} é {numero*2}')
        break
    except:
        print('O valor digitado não é um número válido!')