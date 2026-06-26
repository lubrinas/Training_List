import os
# Limpa o terminal, independente se é Windows ou Linux/Mac
os.system('cls' if os.name == 'nt' else 'clear')
#--------------------------------------------------------------

squares = [x ** 2 for x in range(10)]
print(squares)
print('___________________________________________\n')

# Criando uma matrix 8x8
board = []
 
# for i in range(8):
#     row = [i for i in range(8)]
#     board.append(row)

                        # LINHAS            COLUNAS
board = [[i for i in range(8)] for j in range(8)] # Essa é a forma comprimida do FOR comentado logo acima
# Para acrescentar elementos fazemos:
# board[COLUNA][LINHA] = ELEMENTO DESEJADO

print(board)