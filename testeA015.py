soma = 0
while True:
    n = int(input('Digite um número: '))
    if n == 999:
        break
    soma += n
# Antes: print('A soma foi {}.'.format(soma))
print(f'A soma foi {soma}.')
