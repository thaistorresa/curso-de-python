valores = []
for cont in range(0, 5):
    valores.append(int(input('Digite um número: ')))
for posicao, valor in enumerate(valores):
    print(f'Na posição {posicao} temos {valor}')
