import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import MinMaxScaler

FEATURES = ["Admissoes2025", "Desligamentos2025", "EstoqueDez2025", "VariacaoMedia2025"]


def preparar_features(df: pd.DataFrame):
    X = df[FEATURES].copy()

    # Os três primeiros atributos possuem grande diferença de escala entre municípios.
    # log1p reduz a influência extrema das maiores cidades sem remover registros.
    for col in ["Admissoes2025", "Desligamentos2025", "EstoqueDez2025"]:
        X[col] = np.log1p(X[col].clip(lower=0))

    X = X.fillna(X.median(numeric_only=True))
    scaler = MinMaxScaler()
    X_normalizado = scaler.fit_transform(X)
    return X_normalizado, scaler


def avaliar_k(X, valores_k=range(2, 7)) -> pd.DataFrame:
    linhas = []
    for k in valores_k:
        modelo = KMeans(n_clusters=k, random_state=42, n_init=20)
        rotulos = modelo.fit_predict(X)
        linhas.append({
            "k": k,
            "inercia": modelo.inertia_,
            "silhouette": silhouette_score(X, rotulos)
        })
    return pd.DataFrame(linhas)


def executar_kmeans(df: pd.DataFrame, k: int = 3):
    X, scaler = preparar_features(df)
    modelo = KMeans(n_clusters=k, random_state=42, n_init=20)
    rotulos = modelo.fit_predict(X)

    resultado = df.copy()
    resultado["Cluster"] = rotulos

    medias_estoque = resultado.groupby("Cluster")["EstoqueDez2025"].mean().sort_values()
    ordem = list(medias_estoque.index)
    nomes = {
        ordem[0]: "Baixa movimentação",
        ordem[1]: "Movimentação intermediária",
        ordem[2]: "Alta movimentação"
    }
    resultado["Perfil"] = resultado["Cluster"].map(nomes)
    return resultado, modelo, scaler


def resumo_clusters(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby(["Cluster", "Perfil"], as_index=False)
        .agg(
            Municipios=("Municipio", "count"),
            MediaAdmissoes=("Admissoes2025", "mean"),
            MediaDesligamentos=("Desligamentos2025", "mean"),
            MediaSaldo=("Saldo2025", "mean"),
            MediaEstoque=("EstoqueDez2025", "mean"),
            MediaVariacao=("VariacaoMedia2025", "mean")
        )
        .sort_values("MediaEstoque"))
