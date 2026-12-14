def ler_arquivo_seguro(nome):
    try:
        with open(nome, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                print(linha)
    except FileNotFoundError:
        print('O arquivo não existe!')
        return ''
    except Exception as e:
        print(f'O erro {e} ocorreu')
        return None

ler_arquivo_seguro('renan.csv')