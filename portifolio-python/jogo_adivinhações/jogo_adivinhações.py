import random
numero_secreto = random.randint(1,100)
while True:
    usuario = int(input('digite um número \n'))
    if usuario == numero_secreto:
      print('Você acertou!')
      break

    elif usuario > numero_secreto:
       print('Você errou, tente um número menor!')

    else:
       print('Continue tentando!')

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