import os
# Limpa o terminal, independente se é Windows ou Linux/Mac
os.system('cls' if os.name == 'nt' else 'clear')
#--------------------------------------------------------------

# Verifica qual o MAIOR número da lista
my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
print(my_list)
largest = my_list[0]

for i in range(1, len(my_list)):
    if my_list[i] > largest:
        largest = my_list[i]

print('O maior número da lista é:',largest)
print('___________________________________________\n')

print('Agora usando a notação de FOR:')
print(my_list)
largest = my_list[0]
 
for i in my_list[1:]: # Começa no 2º elemento para evitar comparar o primeiro com ele mesmo
    if i > largest:
        largest = i
 
print('O maior número da lista é:',largest)
print('___________________________________________\n')

print('Como procurar um elemento dentro da lista?')
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(my_list,'\n')
to_find = 5 # Pode ser feito pedido para o usuário colocar o número q ele deseja

found = False
 
for i in range(len(my_list)):
    found = my_list[i] == to_find
    if found:
        break

print('O elemento desejado é o número 5.') 
if found:
    print("Elemento encontrado no índice:", i)
else:
    print("Elemento NÃO EXISTE na lista.")