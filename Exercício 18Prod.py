# Declarar as variáveis
n1 = 0
n2 = 0
resultado = 0

#Inicio
def calcular_diferenca():
    global n1, n2, resultado
    if n1 > n2:
        resultado = n1 - n2
    else:
        resultado = n2 - n1

def main():
    global n1, n2
    n1 = int(input("Digite o primeiro número: "))
    n2 = int(input("Digite o segundo número: "))
    calcular_diferenca()
    print(f"A diferença é: {resultado}")

main()
#Fim