
while True:
    print(""" 
--- Verificador de Senha Forte ---\n
Uma senha forte deve ter no mínimo 8 caracteres e conter pelo menos um número.\n
Digite 'sair' a qualquer momento para encerrar o programa
 """)
    print("-" * 35)
    senha = input('Digite a senha o digite sair: ').lower()
    if senha == 'sair':
        break
    if len(senha) < 8:
        print('Senha fraca, tente novamente!')
        continue
    
    tem_numero = False
    for caracter in senha:
        if caracter.isdigit():
            tem_numero = True
            break
    if tem_numero == True:
        break
    else:
        print('Senha fraca, tente novamente!')

print('Programa Encerrado!')