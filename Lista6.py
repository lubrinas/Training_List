import os
# Limpa o terminal, independente se é Windows ou Linux/Mac
os.system('cls' if os.name == 'nt' else 'clear')
#--------------------------------------------------------------

# Lista de origem codificada no código
lista_original = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]

# Lista temporária para armazenar valores únicos
lista_unica = []

# Lógica para remover repetições
for numero in lista_original:
    if numero not in lista_unica:
        lista_unica.append(numero)

# Exibição do resultado
print("Lista original:", lista_original)
print("Lista sem duplicatas:", lista_unica)