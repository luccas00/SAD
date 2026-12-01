from pathlib import Path
from src.preprocessamento import carregar_e_preprocessar
from src.agrupamento import preparar_features, avaliar_k, executar_kmeans, resumo_clusters
from src.visualizacao import gerar_graficos

BASE = Path(__file__).resolve().parent
ARQUIVO = BASE / "data" / "3-tabelas_Dezembro de 2025.xlsx"
OUTPUT = BASE / "output"


def main():
    OUTPUT.mkdir(exist_ok=True)

    print("Carregando e pré-processando a base...")
    dados = carregar_e_preprocessar(ARQUIVO)
    print(f"Municípios de Minas Gerais encontrados: {len(dados)}")

    X, _ = preparar_features(dados)
    metricas = avaliar_k(X)
    metricas.to_csv(OUTPUT / "metricas_k.csv", index=False, encoding="utf-8-sig")
    print("\nAvaliação de k:")
    print(metricas.to_string(index=False))

    # k=3 foi escolhido para obter três perfis interpretáveis de municípios.
    resultado, modelo, _ = executar_kmeans(dados, k=3)
    resumo = resumo_clusters(resultado)

    resultado.to_csv(OUTPUT / "municipios_mg_clusters.csv", index=False, encoding="utf-8-sig")
    resumo.to_csv(OUTPUT / "resumo_clusters.csv", index=False, encoding="utf-8-sig")
    gerar_graficos(resultado, metricas, OUTPUT / "graficos")

    print("\nResumo dos clusters:")
    print(resumo.to_string(index=False))
    print(f"\nErro do agrupamento (inércia/SSE) para k=3: {modelo.inertia_:.4f}")
    print("\nArquivos gerados na pasta output.")


if __name__ == "__main__":
    main()
