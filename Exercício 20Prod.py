#Declarar as variáveis

a = 0.0
b = 0.0
c = 0.0
delta = 0.0
x1 = 0.0
x2 = 0.0

#Inicio
def calcular_raizes():
    global a, b, c, delta, x1, x2
    delta = (b ** 2) - (4 * a * c)
    if delta >= 0:
        raiz_delta = delta ** 0.5
        x1 = (-b + raiz_delta) / (2 * a)
        x2 = (-b - raiz_delta) / (2 * a)
        print(f"Delta: {delta}")
        print(f"Raiz 1 (x1): {x1}")
        print(f"Raiz 2 (x2): {x2}")
    else:
        print(f"Delta: {delta}")
        print("Não existem raízes reais (Delta negativo).")

def main():
    global a, b, c
    print("--- Calculadora de Equação do 2º Grau ---")
    a = float(input("Digite o valor de A: "))
    while a == 0:
        print("O valor de A não pode ser zero!")
        a = float(input("Digite o valor de A novamente: "))
    b = float(input("Digite o valor de B: "))
    c = float(input("Digite o valor de C: "))
    calcular_raizes()

main()
# Fim