import os
# Limpa o terminal, independente se é Windows ou Linux/Mac
os.system('cls' if os.name == 'nt' else 'clear')
#--------------------------------------------------------------

my_list = [10, 8, 6, 4, 2]
print('Original:',my_list)

new_list = my_list[:] # Uma nova lista é criada copiando todos os elementos da outra
print('Cópia:',new_list)

new_list = my_list[1:3] # Uma nova lista é criada copiando os elmentos de 1 a 3-1 da outra
print('De 1 a 3-1:',new_list)
print('___________________________________________\n')

new_list = my_list[1:-1] # START em 1 e END em -1 (Antes do último elemento. Se fosse -2, antes dos 2 últimos elementos e assim por diante.)
print('De 1 a fim-1:',new_list)
print('___________________________________________\n')

# Se omitir START, então a notação é...: my_list[0     :end]
# Se omitir END, então a notação é.....: my_list[start :len(my_list)]

# Ao usarmos DEL também é possível delimitar START e END. Se não usarmos o colchetes, deleta-se a lista, não só os elementos. Veja:
my_list = [10, 8, 6, 4, 2]
print('Deletando do elemento 1 até o 3-1:')
del my_list[1:3]
print(my_list)
print('___________________________________________\n')

my_list = [10, 8, 6, 4, 2]
print('Deletando TODOS os elementos:')
del my_list[:]
print(my_list)

# Nesse último caso a lista em si é deletada. Logo o print(my_list) daria erro de execução
# my_list = [10, 8, 6, 4, 2]
# del my_list
# print(my_list)
print('___________________________________________\n')

my_list = [0, 3, 12, 8, 2]
print(my_list,'\n')

print('5 está na lista?',5 in my_list)          # IN verifica se está e devolve True ou False
print('5 NÃO está na lista?',5 not in my_list)  # NOT IN verifica se NÃO está e devolve True ou False
print('12 está na lista?',12 in my_list)