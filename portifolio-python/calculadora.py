usuario1 = int(input('digite um número \n'))
usuario2 = int(input('digite outro número \n'))

print('1 soma')
print('2 subtracao')
print('3 divisao')
print('4 multiplicaçao')

op = input('opcão:')

if op == '1':

     resultado = usuario1 + usuario2
     print(resultado)
elif op == '2':
    resultado = usuario1 - usuario2
    print(resultado)


elif op == '3':
  if usuario2 == 0:
      print('erro, não pode dividir por 0')
  else:
    resultado = usuario1 / usuario2
    print(resultado)

elif op == '4':
   resultado = usuario1 * usuario2
   print(resultado)

else:
   print('opçao invalida')






