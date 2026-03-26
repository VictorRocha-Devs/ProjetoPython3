# Inicio
def calcular_investimento(tipo, valor):
    if tipo == 1:
        print(f"Poupança (3%): R$ {valor * 1.03:.2f}")
    elif tipo == 2:
        print(f"Renda Fixa (5%): R$ {valor * 1.05:.2f}")
    else:
        print("Tipo inválido.")

def main():
    t = int(input("Tipo (1-Poupança, 2-Renda Fixa): "))
    v = float(input("Valor: "))
    calcular_investimento(t, v)

main()
# Fim