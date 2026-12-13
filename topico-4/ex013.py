numero1 = numero2 = operacao = ''
while True:
    try:
        while numero1 != 'sair':
            numero1 = str(input('Primeiro número: '))
            numero2 = str(input('Segundo número: '))
            operacao = str(input('Operação[+, -, *, /]: '))
            numero1 = int(numero1)
            numero2 = int(numero2)
            if operacao == '+':
                resultado = numero1 + numero2
            elif operacao == '-':
                resultado = numero1 - numero2
            elif operacao == '*':
                resultado = numero1 * numero2
            elif operacao == '/':
                resultado = numero1 / numero2
            print(resultado)
        break
    except ZeroDivisionError:
        print('Não é possível dividir por zero!')
    except:
        print('O valor digitado é inválido! Tente novamente')