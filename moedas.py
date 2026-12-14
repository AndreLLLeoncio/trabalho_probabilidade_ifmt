import random

from grafico import grafico_moedas

# Quantidades de simulações
N = [10, 100, 1000, 10000, 100000]

# Probabilidade teórica
probabilidade_teorica = 0.25

sucessos = 0
resultados = []

# Simulação
for i in range(1, max(N) + 1):

    moeda1 = random.choice(["Cara", "Coroa"])
    moeda2 = random.choice(["Cara", "Coroa"])

    if moeda1 == "Cara" and moeda2 == "Cara":
        sucessos += 1

    if i in N:
        probabilidade = sucessos / i
        resultados.append(probabilidade)

        print(f"Simulações: {i}")
        print(f"Probabilidade experimental: {probabilidade:.4%}")
        print(f"Probabilidade teórica: {probabilidade_teorica:.2%}")
        print("-" * 40)

# Gráfico
grafico_moedas(N, resultados, probabilidade_teorica)