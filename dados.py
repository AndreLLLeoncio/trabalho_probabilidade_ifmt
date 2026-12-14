
import random
import matplotlib.pyplot as plt

# Quantidade de simulações
N = 100000

# Probabilidades teóricas
teoricas = {
    "A": 6/36,
    "B": 6/36,
    "C": 9/36,
    "D": 11/36
}

# Contadores
contadores = {
    "A": 0,
    "B": 0,
    "C": 0,
    "D": 0
}

# Pontos para o gráfico de evolução
pontos = [10, 100, 1000, 10000, 100000]

evolucao = {
    "A": [],
    "B": [],
    "C": [],
    "D": []
}

# Simulações
for i in range(1, N + 1):

    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)

    soma = dado1 + dado2

    # Evento A: soma igual a 7
    if soma == 7:
        contadores["A"] += 1

    # Evento B: soma maior que 9
    if soma > 9:
        contadores["B"] += 1

    # Evento C: os dois resultados são pares
    if dado1 % 2 == 0 and dado2 % 2 == 0:
        contadores["C"] += 1

    # Evento D: pelo menos um dado apresenta 6
    if dado1 == 6 or dado2 == 6:
        contadores["D"] += 1

    # Registrar resultados nos pontos definidos
    if i in pontos:
        for evento in contadores:
            evolucao[evento].append(
                contadores[evento] / i
            )

# Mostrar resultados
print("RESULTADOS DAS SIMULAÇÕES")
print("=" * 55)

for evento in contadores:

    experimental = contadores[evento] / N
    teorica = teoricas[evento]

    print(f"\nEvento {evento}")
    print(f"Probabilidade teórica: {teorica:.4%}")
    print(f"Probabilidade experimental: {experimental:.4%}")
    print(f"Diferença: {abs(teorica - experimental):.4%}")

# Gráfico comparativo
eventos = ["A", "B", "C", "D"]

valores_teoricos = [teoricas[e] for e in eventos]
valores_experimentais = [
    contadores[e] / N for e in eventos
]

posicoes = range(len(eventos))
largura = 0.35

plt.figure(figsize=(9, 5))

plt.bar(
    [p - largura/2 for p in posicoes],
    valores_teoricos,
    largura,
    label="Probabilidade teórica"
)

plt.bar(
    [p + largura/2 for p in posicoes],
    valores_experimentais,
    largura,
    label="Probabilidade experimental"
)

plt.xticks(posicoes, eventos)
plt.xlabel("Eventos")
plt.ylabel("Probabilidade")
plt.title("Comparação das probabilidades dos eventos")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("graficos/grafico_dados.png")
plt.show()

# Gráfico de evolução das probabilidades
plt.figure(figsize=(10, 6))

for evento in eventos:

    plt.plot(
        pontos,
        evolucao[evento],
        marker="o",
        label=f"Evento {evento}"
    )

    plt.axhline(
        y=teoricas[evento],
        linestyle="--",
        alpha=0.5
    )

plt.xscale("log")
plt.xlabel("Quantidade de simulações")
plt.ylabel("Probabilidade experimental")
plt.title("Evolução das probabilidades dos eventos")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("graficos/evolucao_dados.png")
plt.show()
