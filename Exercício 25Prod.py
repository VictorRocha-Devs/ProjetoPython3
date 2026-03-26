# Declarar variáveis
h1 = m1 = h2 = m2 = total_m = 0

# Inicio
def calcular_tempo():
    global h1, m1, h2, m2, total_m
    inicio = (h1 * 60) + m1
    fim = (h2 * 60) + m2
    if fim < inicio:
        total_m = (1440 - inicio) + fim
    else:
        total_m = fim - inicio

def main():
    global h1, m1, h2, m2
    h1 = int(input("Hora Início: "))
    m1 = int(input("Minuto Início: "))
    h2 = int(input("Hora Fim: "))
    m2 = int(input("Minuto Fim: "))
    calcular_tempo()
    print(f"Duração: {total_m // 60}h e {total_m % 60}min")

main()
# Fim