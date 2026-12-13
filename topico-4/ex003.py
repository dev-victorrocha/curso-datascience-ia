from datetime import datetime
agora = datetime.now().strftime('%d/%m/%Y %H:%M')
                                
anotacao = str(input('Digite sua anotação: '))
with open('diario.txt', 'a', encoding='utf-8') as arquivo:
    arquivo.write(f'{agora}\n')
    arquivo.write(f'{anotacao}\n')