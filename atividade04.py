par = []
impar = []

while True:
    try:
        num = input('Insira um número inteiro ou fim para sair: ').lower()
        if num == 'fim':
            break
        num = int(num)
        if num % 2 == 0:
            par.append(num)
        else:
            impar.append(num)
        
            
    except:
            print('Error, Insira um número inteiro!')

print(f'Foram digitados {len(par)} pares e {len(impar)} impares!')
    
    