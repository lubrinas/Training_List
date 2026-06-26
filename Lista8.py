import os
# Limpa o terminal, independente se é Windows ou Linux/Mac
os.system('cls' if os.name == 'nt' else 'clear')
#--------------------------------------------------------------

# Etapa 1: Criar uma lista vazia chamada beatles
beatles = []
print("Etapa 1:", beatles)

# Etapa 2: Adicionar John Lennon, Paul McCartney e George Harrison
beatles.append("John Lennon")
beatles.append("Paul McCartney")
beatles.append("George Harrison")
print("Etapa 2:", beatles)

# Etapa 3: Adicionar Stu Sutcliffe e Pete Best usando loop e append()
novos_membros = ["Stu Sutcliffe", "Pete Best"]
for membro in novos_membros:
    beatles.append(membro)
print("Etapa 3:", beatles)

# Etapa 4: Remover Stu Sutcliffe e Pete Best
# Pete Best é o último (índice -1 ou 4), Stu Sutcliffe é o penúltimo (índice 3)
# Removendo primeiro o último para não alterar o índice do penúltimo antes da hora
del beatles[-1]
del beatles[-1]
print("Etapa 4:", beatles)

# Etapa 5: Adicionar Ringo Starr ao início da lista
beatles.insert(0, "Ringo Starr")
print("Etapa 5:", beatles)

# Verificação final
print("A formação final é:", beatles)