pessoas = []
dados = ['Pedro', 25]
pessoas.append(dados[:])
dados[0] = 'Maria'
print(dados)
print(pessoas)
