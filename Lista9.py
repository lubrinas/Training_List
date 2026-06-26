import os
# Limpa o terminal, independente se é Windows ou Linux/Mac
os.system('cls' if os.name == 'nt' else 'clear')
#--------------------------------------------------------------

# O número de dias para um par ano-mês depende da verificação de anos bissextos para o mês de 
# fevereiro. 
#
# -> Passo 1: Definir a lógica de ano bissexto
# Para determinar se fevereiro tem 28 ou 29 dias, usamos a regra: um ano é bissexto se for 
# divisível por 4, exceto anos de centenário (divisíveis por 100), a menos que também sejam 
# divisíveis por 400. 
#
# -> Passo 2: Mapear a duração dos meses
# Utilizamos uma lista onde o índice corresponde ao mês. O índice 0 pode ser preenchido com
# um valor nulo para que o índice 1 corresponda a janeiro. Fevereiro (índice 2) é ajustado
# dinamicamente com base no resultado da função bissexta.
#
# -> Passo 3: Implementação da função principal
# A função days_in_month verifica primeiro se o mês e o ano são válidos (mês entre 1 e 12).
# Se forem, ela consulta a lista de dias.

def is_year_leap(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False

def days_in_month(year, month):
    # Validação de argumentos
    if year < 1 or month < 1 or month > 12:
        return None
    
    # Lista com a quantidade de dias (Janeiro a Dezembro)
    days_per_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    # Ajuste para fevereiro em anos bissextos
    if month == 2 and is_year_leap(year):
        return 29
    
    return days_per_month[month - 1]

# Código de teste expandido
test_years = [1900, 2000, 2016, 1987, 2024, -1]
test_months = [2, 2, 1, 11, 2, 5]
test_results = [28, 29, 31, 30, 29, None]

for i in range(len(test_years)):
    yr = test_years[i]
    mo = test_months[i]
    print(yr, mo, "->", end=" ")
    result = days_in_month(yr, mo)
    if result == test_results[i]:
        print("OK")
    else:
        print("Falhou")