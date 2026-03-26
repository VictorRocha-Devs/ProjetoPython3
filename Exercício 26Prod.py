# Declarar as variáveis 
n1 = 0
n2 = 0
maior = 0
menor = 0

# Inicio
def verificar_multiplo():
    global n1, n2, maior, menor
    if n1 > n2:
        maior = n1
        menor = n2
    else:
        maior = n2
        menor = n1
    if menor == 0:
        print("Erro: Não é possível dividir por zero para verificar múltiplos.")
    else:
        if maior % menor == 0:
            print(f"O maior número ({maior}) É múltiplo do menor ({menor}).")
        else:
            print(f"O maior número ({maior}) NÃO é múltiplo do menor ({menor}).")

def main():
    global n1, n2
    print("--- Verificador de Múltiplos ---")
    n1 = int(input("Digite o primeiro número inteiro: "))
    n2 = int(input("Digite o segundo número inteiro: "))
    verificar_multiplo()

main()
# Fim