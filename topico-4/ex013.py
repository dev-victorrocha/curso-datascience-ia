def calcula_resultado():
    while True:
        try:
            opcao = str(input('Deseja realizar uma nova operação? [S/N]: ')).lower()
            if opcao == 's':
                numero1 = float(input('Número 1: '))
                numero2 = float(input('Número 2: '))
                operacao = str(input('Operação [+,-,/,*]: '))
                if operacao == '+':
                    resultado = numero1 + numero2
                elif operacao == '-':
                    resultado = numero1 - numero2
                elif operacao == '/':
                    resultado = numero1 / numero2
                elif operacao == '*':
                    resultado = numero1 * numero2
                print(resultado)
            elif opcao == 'n':
                print('Obrigado por usar o sistema!')
                break
            else:
                print('Digite uma resposta válida...')        
        except ZeroDivisionError:
            print('Não é possível dividir por zero!')
        except:
            print('O valor digitado é inválido.')

calcula_resultado()