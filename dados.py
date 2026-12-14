import random

from grafico import grafico_comparativo, grafico_evolucao

random.seed(42)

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

# Gráficos
eventos = ["A", "B", "C", "D"]

valores_teoricos = [teoricas[e] for e in eventos]
valores_experimentais = [
    contadores[e] / N for e in eventos
]

grafico_comparativo(eventos, valores_teoricos, valores_experimentais)
grafico_evolucao(pontos, evolucao, teoricas)