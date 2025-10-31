notas = []
soma = 0
while True:
    while True:
        nota = input('Insira uma nota: ')
        try:
            nota = float(nota)
            if nota >= 0 and nota <= 10:
                notas.append(nota)
            break
        except:
            print('ERRO, Insira apenas números!!')
    
    sair = input('Deseja continuar [S/N]: ').upper()
    if sair == 'S':
        continue
    else:
        break

for i in notas:
    soma += i

media = soma/len(notas)

print(f'A média da turma é {media:.2f}')
