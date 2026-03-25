import random
numero_aleatorio = random.randint(1,20)
tentativas = 0
while tentativas < 3:
    usuario = int(input('digite um número \n'))
    if usuario == numero_aleatorio:
       print('você acertou!')
       break

    tentativas = tentativas + 1

print('O numero era',numero_aleatorio)