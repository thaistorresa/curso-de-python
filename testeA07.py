n1 = int(input('Digite um número:'))
n2 = int(input('Digite outro número:'))
s = n1 + n2
sub = n1 - n2
m = n1 * n2
d = n1 / n2
p = n1 ** n2
di = n1 // n2
print('A soma dos números é {}, \n a subtração {} \n e a multiplicação {}.'.format (s, sub, m), end=' ')
print('Já a divisão é {:.3f}, \n a potência {} \n e a divisão inteira {}.' .format(d, p, di))
