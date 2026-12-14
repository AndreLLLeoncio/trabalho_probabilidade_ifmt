import os

import matplotlib.pyplot as plt

PASTA = "graficos"


def salvar_e_mostrar(nome_arquivo):
    """Ajusta o layout, salva o gráfico na pasta e exibe na tela."""
    os.makedirs(PASTA, exist_ok=True)
    plt.tight_layout()
    plt.savefig(os.path.join(PASTA, nome_arquivo))
    plt.show()


def grafico_comparativo(eventos, valores_teoricos, valores_experimentais,
                        nome_arquivo="grafico_dados.png",
                        titulo="Comparação das probabilidades dos eventos"):
    """Barras: probabilidade teórica x experimental de cada evento."""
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
    plt.title(titulo)
    plt.legend()
    plt.grid(axis="y", alpha=0.3)

    salvar_e_mostrar(nome_arquivo)


def grafico_evolucao(pontos, evolucao, teoricas):
    """Linhas: evolução das probabilidades dos eventos dos dados."""
    plt.figure(figsize=(10, 6))

    for evento in evolucao:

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

    salvar_e_mostrar("evolucao_dados.png")


def grafico_moedas(quantidades, resultados, probabilidade_teorica):
    """Linha: evolução da probabilidade no lançamento de duas moedas."""
    plt.figure(figsize=(10, 5))

    plt.plot(quantidades, resultados, marker="o",
             label="Probabilidade experimental")

    plt.axhline(y=probabilidade_teorica,
                color="red", linestyle="--",
                label=f"Probabilidade teórica ({probabilidade_teorica:.0%})")

    plt.xscale("log")
    plt.xlabel("Quantidade de simulações")
    plt.ylabel("Probabilidade")
    plt.title("Simulação do lançamento de duas moedas")
    plt.legend()
    plt.grid(True)

    salvar_e_mostrar("evolucao_moedas.png")