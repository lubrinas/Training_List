import os
# Limpa o terminal, independente se é Windows ou Linux/Mac
os.system('cls' if os.name == 'nt' else 'clear')
#--------------------------------------------------------------


lista = [111, 1, 74654, 22, 89]
print('Comprimento da lista é..: ',len(lista))
print("Conteúdo da lista é.....:", lista) # Imprimindo conteúdo da lista anterior.
print('-------------------------------------------------------')

del lista[3] # Removendo o segundo elemento da lista.
# print(lista[4]) Daria o erro "Out of range", não existe o elemento 4  da lista.
# lista[4] = 1 Também daria um erro, pq não existe mais o elemento 4 da lista.
print('O elemento 3 da lista foi DELETADO!!!')
print("Comprimento da NOVA lista..:", len(lista)) # Imprimindo novo comprimento da lista.
print("Conteúdo da NOVA lista.....:", lista) # Imprimindo conteúdo da lista atual.
print('-------------------------------------------------------')

print('Esse é o elemento -1 da lista:',lista[-1]) # elementos negativos contam do último pra trás. Vai printar 89 no terminal
print('Esse é o elemento -3 da lista:',lista[-3]) # Vai printar 1 no terminal
print('-------------------------------------------------------\n')

print("Comprimento da lista..:", len(lista)) # Imprimindo novo comprimento da lista.
print("Conteúdo da lista.....:", lista,'\n') # Imprimindo conteúdo da lista atual.

print('Estou inserindo o número 4 ao final da lista.\n')
lista.append(4) # append é um método q insere um elemento no final da lista

print("Comprimento da lista..:", len(lista)) # Imprimindo novo comprimento da lista.
print("Conteúdo da lista.....:", lista,'\n') # Imprimindo conteúdo da lista atual.

print('Estou inserindo o número 123 na 3 posição da lista.\n')
lista.insert(2,123) # insert é um método q insere um elemento na posição dita no primeiro argumento

print("Comprimento da lista..:", len(lista)) # Imprimindo novo comprimento da lista.
print("Conteúdo da lista.....:", lista,'\n') # Imprimindo conteúdo da lista atual.
print('-------------------------------------------------------\n')

my_list = []  # Criando uma lista vazia
print('Lista inicial:',my_list)

for i in range(5): # Coloque breakpoint nessa e na linha de baixo e observe os valores de i e da lista.
    my_list.insert(0, i + 1)
 
print('Lista final:',my_list)