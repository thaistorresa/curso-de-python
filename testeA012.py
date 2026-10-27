nome = str(input('Qual é o seu nome? ')).title()
if nome == 'Thais':
    print('Que nome bonito!')
elif nome == 'Maria' or nome == 'João' or nome == 'Ana':
    print('Seu nome é bem comum no Brasil!')
elif nome in 'Jéssica Camila Tati':
    print('Belo nome feminino!')
else:
    print('Seu nome é bem normal!')
print('Tenha um bom dia, {}!'.format(nome))