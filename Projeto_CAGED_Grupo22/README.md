# CSI605 — Projeto Prático II — Grupo 22

## Tema
Agrupamento de municípios de Minas Gerais conforme padrões do mercado de trabalho formal utilizando dados do Novo CAGED.

Apresentacao: https://youtu.be/-gLEOg93FgM

## Base
Arquivo oficial: `3-tabelas_Dezembro de 2025.xlsx`  
Aba utilizada: **Tabela 8.1 — Evolução mensal de estoque, admissões, desligamentos e saldo por município — série com ajustes**.

## Recorte
- Unidade da Federação: Minas Gerais (MG)
- Período: janeiro a dezembro de 2025
- Municípios encontrados: 853

## Atributos utilizados no agrupamento
- Admissões acumuladas em 2025
- Desligamentos acumulados em 2025
- Estoque de empregos em dezembro de 2025
- Variação relativa média em 2025

O saldo anual é mantido para interpretação dos grupos, mas não entra como atributo do K-Means porque é diretamente derivado de admissões e desligamentos.

## Pré-processamento
1. Seleção da Tabela 8.1.
2. Filtro de Minas Gerais.
3. Seleção somente do ano de 2025.
4. Conversão dos campos numéricos.
5. Remoção de duplicidades por código de município.
6. Transformação `log1p` em admissões, desligamentos e estoque para reduzir a influência das maiores cidades.
7. Normalização Min-Max.

## Agrupamento
Algoritmo: **K-Means**.

São testados valores de `k` entre 2 e 6, registrando:
- Inércia (SSE), usada como erro do agrupamento;
- Silhouette Score, como apoio à avaliação.

Para o relatório final foi utilizado **k = 3**, produzindo perfis de baixa, intermediária e alta movimentação.

## Como executar
```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Instale as dependências:
```bash
pip install -r requirements.txt
```

Execute:
```bash
python main.py
```

## Saídas
- `output/municipios_mg_clusters.csv`
- `output/resumo_clusters.csv`
- `output/metricas_k.csv`
- `output/graficos/01_metodo_cotovelo.png`
- `output/graficos/02_silhouette.png`
- `output/graficos/03_clusters_admissoes_desligamentos.png`
- `output/graficos/04_estoque_saldo_clusters.png`

## Observação sobre salário
A Tabela 8.1 fornece dados municipais de estoque, admissões, desligamentos, saldo e variação. O arquivo possui salário médio na Tabela 9, mas apenas em nível agregado mensal, não por município. Por isso, salário não foi utilizado no agrupamento municipal para evitar atribuir a todos os municípios um mesmo valor agregado.
