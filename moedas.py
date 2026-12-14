
import random
import matplotlib.pyplot as plt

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
plt.figure(figsize=(10, 5))

plt.plot(N, resultados, marker="o",
         label="Probabilidade experimental")

plt.axhline(y=probabilidade_teorica,
            color="red", linestyle="--",
            label="Probabilidade teórica (25%)")

plt.xscale("log")
plt.xlabel("Quantidade de simulações")
plt.ylabel("Probabilidade")
plt.title("Simulação do lançamento de duas moedas")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("graficos/grafico_moedas.png")
plt.show()
