lista = []
while True:
    usuario = input('digite sua tarefa \n')
    if usuario == 'exit':
     break

    lista.append(usuario)

print('tarefas cadastradas')
print(lista)

