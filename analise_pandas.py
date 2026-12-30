"""Versão alternativa da análise da ClearBank usando pandas."""
import json

import numpy as np
import pandas as pd


def carregar_dados(caminho):
    """Lê o CSV e mantém apenas as linhas válidas."""
    df = pd.read_csv(caminho, dtype=str, keep_default_na=False)
    df = df.apply(lambda coluna: coluna.str.strip())
    formato_ok = df["data"].str.fullmatch(r"\d{4}-\d{2}-\d{2}")
    df["id"] = pd.to_numeric(df["id"], errors="coerce")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df["data"] = pd.to_datetime(df["data"].where(formato_ok), format="%Y-%m-%d", errors="coerce")

    validas = (
        df["id"].notna()
        & df["data"].notna()
        & (df["cliente_id"] != "")
        & df["tipo"].isin(["credito", "debito"])
        & (df["valor"] > 0)
        & np.isfinite(df["valor"])
    )
    return df[validas].drop_duplicates(subset="id")


def resumir_por_mes(df):
    """Agrupa por mês com groupby e calcula as métricas."""
    df = df.assign(
        mes=df["data"].dt.strftime("%Y-%m"),
        credito=df["valor"].where(df["tipo"] == "credito", 0),
        debito=df["valor"].where(df["tipo"] == "debito", 0),
    )
    resumo = df.groupby("mes").agg(
        quantidade=("valor", "size"),
        total_credito=("credito", "sum"),
        total_debito=("debito", "sum"),
        media=("valor", "mean"),
        maior_valor=("valor", "max"),
        menor_valor=("valor", "min"),
    )
    resumo.insert(3, "saldo", resumo["total_credito"] - resumo["total_debito"])
    return resumo.round(2)


def comparar_com_nativo(resumo, caminho_json):
    """Verifica se os números do pandas batem com os do relatorio.json."""
    with open(caminho_json, encoding="utf-8") as arquivo:
        nativo = pd.DataFrame.from_dict(json.load(arquivo)["resumo_mensal"], orient="index")
    if list(nativo.index) != list(resumo.index):
        return False
    return bool(np.allclose(resumo, nativo[resumo.columns], atol=0.01))


if __name__ == "__main__":
    resumo_pandas = resumir_por_mes(carregar_dados("transacoes.csv"))
    print(resumo_pandas.to_string())
    iguais = comparar_com_nativo(resumo_pandas, "relatorio.json")
    print("\nResultados iguais aos da solução nativa:", "sim" if iguais else "não")
