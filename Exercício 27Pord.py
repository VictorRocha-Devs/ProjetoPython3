# Inicio
def calcular_velocidade(v, e, t):
    # v = voltas, e = extensão, t = tempo
    distancia_km = (v * e) / 1000
    tempo_horas = t / 60
    vm = distancia_km / tempo_horas
    print(f"Velocidade Média: {vm:.2f} km/h")

def main():
    voltas = int(input("Voltas: "))
    ext = float(input("Extensão (m): "))
    tempo = float(input("Tempo (min): "))
    calcular_velocidade(voltas, ext, tempo)

main()
# Fim