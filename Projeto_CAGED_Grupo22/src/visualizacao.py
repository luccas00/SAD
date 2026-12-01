from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def gerar_graficos(df, metricas_k, pasta_saida):
    pasta = Path(pasta_saida)
    pasta.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(7, 4.5))
    plt.plot(metricas_k["k"], metricas_k["inercia"], marker="o")
    plt.xlabel("Número de clusters (k)")
    plt.ylabel("Inércia (SSE)")
    plt.title("Método do Cotovelo")
    plt.tight_layout()
    plt.savefig(pasta / "01_metodo_cotovelo.png", dpi=160)
    plt.close()

    plt.figure(figsize=(7, 4.5))
    plt.plot(metricas_k["k"], metricas_k["silhouette"], marker="o")
    plt.xlabel("Número de clusters (k)")
    plt.ylabel("Silhouette Score")
    plt.title("Silhouette por número de clusters")
    plt.tight_layout()
    plt.savefig(pasta / "02_silhouette.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5.5))
    for perfil, grupo in df.groupby("Perfil"):
        plt.scatter(
            np.log1p(grupo["Admissoes2025"]),
            np.log1p(grupo["Desligamentos2025"]),
            label=perfil,
            alpha=0.65,
            s=18
        )
    plt.xlabel("log(1 + admissões em 2025)")
    plt.ylabel("log(1 + desligamentos em 2025)")
    plt.title("Agrupamento dos municípios de Minas Gerais")
    plt.legend()
    plt.tight_layout()
    plt.savefig(pasta / "03_clusters_admissoes_desligamentos.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5.5))
    for perfil, grupo in df.groupby("Perfil"):
        plt.scatter(
            np.log1p(grupo["EstoqueDez2025"]),
            grupo["Saldo2025"],
            label=perfil,
            alpha=0.65,
            s=18
        )
    plt.xlabel("log(1 + estoque em dez/2025)")
    plt.ylabel("Saldo acumulado em 2025")
    plt.title("Estoque e saldo por perfil de município")
    plt.legend()
    plt.tight_layout()
    plt.savefig(pasta / "04_estoque_saldo_clusters.png", dpi=160)
    plt.close()
