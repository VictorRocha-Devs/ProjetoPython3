# Declarar as variáveis 
a = 0
b = 0
c = 0
d = 0

# Inicio
def organizar_quatro_valores():
    global a, b, c, d
    print("Os números em ordem crescente são:")
    if d > c:
        print(f"{a}, {b}, {c}, {d}")
    elif d > b:
        print(f"{a}, {b}, {d}, {c}")
    elif d > a:
        print(f"{a}, {d}, {b}, {c}")
    else:
        print(f"{d}, {a}, {b}, {c}")

def main():
    global a, b, c, d
    print("--- Ordenação de 4 Valores ---")
    a = int(input("Digite o 1º valor (menor): "))
    b = int(input("Digite o 2º valor (meio): "))
    c = int(input("Digite o 3º valor (maior): "))
    while not (a < b < c):
        print("Erro! Os três primeiros devem ser em ordem crescente.")
        a = int(input("Digite o 1º valor: "))
        b = int(input("Digite o 2º valor: "))
        c = int(input("Digite o 3º valor: "))
    d = int(input("Digite o 4º valor (qualquer ordem): "))
    organizar_quatro_valores()

main()
# Fim