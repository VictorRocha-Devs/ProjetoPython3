# Declarar as variáveis 
numero = 0

# Inicio
def verificar_divisibilidade():
    global numero
    if numero % 2 == 0 and numero % 3 == 0:
        print(f"O número {numero} é divisível por 2 e 3 ao mesmo tempo.")
    else:
        print(f"O número {numero} NÃO é divisível por 2 e 3 simultaneamente.")

def main():
    global numero
    print("--- Verificador de Divisibilidade ---")
    numero = int(input("Digite um valor inteiro: "))
    verificar_divisibilidade()

main()
# Fim