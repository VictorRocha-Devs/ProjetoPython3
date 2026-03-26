# Inicio
def reajustar_preco(p, v):
    if v < 500 and p < 30:
        novo = p * 1.10
    elif (500 <= v < 1000) and (30 <= p < 80):
        novo = p * 1.15
    elif v >= 1000 and p >= 80:
        novo = p * 0.95
    else:
        novo = p
    print(f"Novo preço: R$ {novo:.2f}")

def main():
    preco = float(input("Preço atual: "))
    venda = float(input("Venda mensal: "))
    reajustar_preco(preco, venda)

main()
# Fim