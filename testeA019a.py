pessoas = {'nome': 'Thaís', 'sexo': 'F', 'idade': 24}
for k in pessoas:
    print(k)
for k in pessoas.values():
    print(k)
del pessoas['sexo']
pessoas['peso'] = 52.4
for k, v in pessoas.items():
    print(f'{k}: {v}')