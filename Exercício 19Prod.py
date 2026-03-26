# Declarar as variáveis g
r1 = 0.0
r2 = 0.0
maior = 0.0

#Inicio
def verificar_maior():
    global r1, r2, maior
    if r1 > r2:
        maior = r1
    else:
        maior = r2

def main():
    global r1, r2
    r1 = float(input("Digite o primeiro real: "))
    r2 = float(input("Digite o segundo real: "))
    verificar_maior()
    print(f"O maior é: {maior}")

main()
#Fim