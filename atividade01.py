def soma(x, y):
    return x + y

def subtracao(x, y):
    return x - y

def produto(x, y):
    return x * y

def divisao(x, y):
    return x / y


while True:
    operacoes = ['0', '1', '2', '3', '4']
    operacao = input(""" 
    1 - Soma
    2 - Subtração
    3 - Multiplicação
    4 - Divisão      
    0 - Sair                                    
    Escolha: """)
    if operacao not in operacoes:
        print('Escolha uma das opções válidas 0, 1, 2, 3 ou 4')
        continue
    if operacao == '0':
        break

    while True:    
        num1 = input('Insira o primeiro número: ')
        num2 = input('Insira o segundo número: ')
        try:
            num1 = float(num1)
            num2 = float(num2)
            break
        except:
            print('ERRO, Insira um valor válido!')
    
    if operacao == '1':
        print()
        print(f'{num1} + {num2} = {soma(num1, num2)}')
    elif operacao == '2':
        print()
        print(f'{num1} - {num2} = {subtracao(num1, num2)}')
    elif operacao == '3':
        print()
        print(f'{num1} * {num2} = {produto(num1, num2)}')
    elif operacao == '4':
        print()
        if num1 == 0 or num2 == 0:
             print('Impossível divisão por 0')
             continue
        print(f'{num1} / {num2} = {divisao(num1, num2)}')

print('Volte sempre!')