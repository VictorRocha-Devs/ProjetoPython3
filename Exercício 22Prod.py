# Declarar as variáveis 
v1 = 0
v2 = 0

# Inicio
def mostrar_ordem_crescente():
    global v1, v2
    print("Exibindo em ordem crescente:")
    if v1 < v2:
        print(f"{v1}, {v2}")
    else:
        print(f"{v2}, {v1}")

def main():
    global v1, v2
    v1 = int(input("Digite o primeiro valor inteiro: "))
    v2 = int(input("Digite o segundo valor inteiro: "))
    while v1 == v2:
        print("Erro! Os valores devem ser diferentes.")
        v2 = int(input("Digite o segundo valor novamente (diferente do primeiro): "))
    mostrar_ordem_crescente()

main()
# Fim