import os
# Limpa o terminal, independente se é Windows ou Linux/Mac
os.system('cls' if os.name == 'nt' else 'clear')
#--------------------------------------------------------------

# Lista inicial
chapeu = [1, 2, 3, 4, 5]
print(chapeu)
# Etapa 1: Solicitar ao usuário um número para substituir o do meio (índice 2)
chapeu[2] = int(input("Digite um número inteiro para substituir o do meio: "))

# Etapa 2: Remover o último elemento da lista
del chapeu[-1] #ou chapeu.pop() 

# Etapa 3: Imprimir o comprimento da lista atual
print('Novo tamanho do chapéu:',len(chapeu))
# Opcional: imprimir a lista final para conferência
print(chapeu)