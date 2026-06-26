import os
# Limpa o terminal, independente se é Windows ou Linux/Mac
os.system('cls' if os.name == 'nt' else 'clear')
#--------------------------------------------------------------

my_list = [10, 1, 8, 3, 5]
total = 0

for i in range(len(my_list)):
  total += my_list[i]

print('Soma método 1:',total)

# Acontece a mesma coisa que no 1º FOR, mas de forma mais curta
# já q no 2º o FOR vai até o fim de my_list sem precisar de um
# índice. A variável i q no FOR de cima assumia o valor de índice,
# agora vai recebendo os valores contidos em cada elemento da lista
# e os somando direto em "total" pra guardar a soma.
total = 0
 
for i in my_list:
    total += i
 
print('Soma método 2:',total)
print('___________________________________________\n')

print('Lista Atual.......:',my_list)
print('---Invertendo a lista---')

# Invertendo as posições da lista
length = len(my_list) # usamos uma variável para guardar o tamanho da lista, seja qual for e funcionará como índice

for i in range(length // 2):
    my_list[i], my_list[length - i - 1] = my_list[length - i - 1], my_list[i]
 
print('Lista Invertida...:',my_list)
print('___________________________________________\n')

my_list = [10, 1, 8, 3, 5]
print('Lista Atual.......:',my_list)
print('---Invertendo a lista usando REVERSE---')

my_list.reverse()

print('Lista Invertida...:',my_list)
print('___________________________________________\n')

my_list = [1, 'a', ['Lista', 64, [0, 1], False]]
print('Mostrando my_list completa............:',my_list)
print('Mostrando a lista dentro de my_list...:',my_list[2])
print('___________________________________________\n')


my_list = [8, 10, 6, 2, 4]  # Lista para ordenar
swapped = True  # Em Ture para entrar no loop while
print('Antes da ordenação....:', my_list)
 
while swapped:
    swapped = False  # nenhuma troca até agora
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True  # uma troca ocorreu! Crie breakpoints para observar
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]
 
print('Depois da ordenação...:', my_list)
print('___________________________________________\n')

# Agora usando o método sort q resume toda a operação anterior
my_list = [8, 10, 6, 2, 4]  # Lista para ordenar
print('Lista Emabaralhada........:',my_list)

my_list.sort()  # Entretanto, o próprio Python tem um método de ordenação de listas
print('Lista Ordenada com sort...:',my_list)