import numpy as np
import pandas as pd

MESES_2025 = [
    "Janeiro/2025", "Fevereiro/2025", "Março/2025", "Abril/2025",
    "Maio/2025", "Junho/2025", "Julho/2025", "Agosto/2025",
    "Setembro/2025", "Outubro/2025", "Novembro/2025", "Dezembro/2025"
]


def carregar_e_preprocessar(caminho_excel: str) -> pd.DataFrame:
    """Lê a Tabela 8.1 do Novo CAGED, filtra MG e consolida o ano de 2025."""
    bruto = pd.read_excel(caminho_excel, sheet_name="Tabela 8.1", header=None)

    meses = bruto.iloc[4].ffill()
    metricas = bruto.iloc[5]
    dados = bruto.iloc[6:].copy()

    dados["UF"] = dados.iloc[:, 1].astype(str).str.strip()
    dados["CodigoMunicipio"] = dados.iloc[:, 2].astype(str).str.strip()
    dados["Municipio"] = dados.iloc[:, 3].astype(str).str.strip().str.replace(r"^Mg-", "", regex=True, case=False)

    dados = dados[dados["UF"] == "MG"].copy()

    mapa_colunas = {}
    for idx in range(bruto.shape[1]):
        mes = str(meses.iloc[idx]).strip() if pd.notna(meses.iloc[idx]) else ""
        metrica = str(metricas.iloc[idx]).strip() if pd.notna(metricas.iloc[idx]) else ""
        if mes in MESES_2025 and metrica in {"Estoque", "Admissões", "Desligamentos", "Saldos", "Variação Relativa (%)"}:
            mapa_colunas[(mes, metrica)] = idx

    def serie_anual(metrica: str):
        cols = [mapa_colunas[(mes, metrica)] for mes in MESES_2025 if (mes, metrica) in mapa_colunas]
        valores = dados.iloc[:, cols].apply(pd.to_numeric, errors="coerce")
        return valores.sum(axis=1)

    resultado = dados[["UF", "CodigoMunicipio", "Municipio"]].copy()
    resultado["Admissoes2025"] = serie_anual("Admissões")
    resultado["Desligamentos2025"] = serie_anual("Desligamentos")
    resultado["Saldo2025"] = serie_anual("Saldos")

    col_estoque_dez = mapa_colunas[("Dezembro/2025", "Estoque")]
    resultado["EstoqueDez2025"] = pd.to_numeric(dados.iloc[:, col_estoque_dez], errors="coerce")

    cols_var = [mapa_colunas[(mes, "Variação Relativa (%)")] for mes in MESES_2025 if (mes, "Variação Relativa (%)") in mapa_colunas]
    resultado["VariacaoMedia2025"] = dados.iloc[:, cols_var].apply(pd.to_numeric, errors="coerce").mean(axis=1)

    resultado = resultado.dropna(subset=["EstoqueDez2025"]).drop_duplicates(subset=["CodigoMunicipio"]).reset_index(drop=True)
    return resultado
