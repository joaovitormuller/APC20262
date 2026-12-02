import os

import numpy as np
import pandas as pd

PASTA = os.path.dirname(os.path.abspath(__file__)) + "/"

print("\nEtapa 0")
print(pd.__version__)

print("\nEtapa 1")
mor = pd.read_csv(PASTA + "moradores_parcial.csv", sep=";", decimal=",", encoding="utf-8-sig")
dom = pd.read_csv(PASTA + "domicilios.csv", sep=";", decimal=",", encoding="utf-8-sig", low_memory=False)
dic = pd.read_excel(PASTA + "dicionario_de_variaveis_pdada_2024_público.xlsx", sheet_name="moradores")
dic["Coluna"] = dic["Coluna"].ffill()

print(mor.shape)
print(mor.head())
mor.info()
print(mor.columns.tolist())

print(dic[dic["Coluna"] == "escolaridade"])

print("1a. mor:", mor.shape, "dom:", dom.shape)
print("1b.", mor.dtypes.value_counts())
print("1c.", dic[dic["Coluna"].isin(["localidade", "idade_calculada", "id_genero", "renda_ind", "peso_mor"])].to_string())
print("1d.", mor.describe())

print("\nEtapa 2")
cols = ["localidade", "idade_calculada", "id_genero", "escolaridade", "renda_ind", "peso_mor"]
m = mor[cols].copy()

m["renda_ind"] = m["renda_ind"].replace([99999, 88888], np.nan)
print(m["renda_ind"].isna().sum(), "rendas ausentes")

escolaridade_nome = {
    1: "Sem instrução", 2: "Fundamental incompleto", 3: "Fundamental completo",
    4: "Médio incompleto", 5: "Médio completo", 6: "Superior incompleto",
    7: "Superior completo", 8: "Sem classificação",
}
m["escolaridade_txt"] = m["escolaridade"].map(escolaridade_nome)

print("2a. média antes:", mor["renda_ind"].mean(), "depois:", m["renda_ind"].mean())

genero_nome = {1: "Cisgênero", 2: "Transgênero", 3: "Outro", 99999: "Não se aplica/sem classificação"}
m["genero_txt"] = m["id_genero"].map(genero_nome)
print("2b.", m["genero_txt"].value_counts())

print("2c.", m[["escolaridade", "idade_calculada"]].isin([99999, 88888]).sum())

print("\nEtapa 3")
adultos = m[m["idade_calculada"] >= 18]
mulheres_adultas = m[(m["idade_calculada"] >= 18) & (mor["E03"] == 2)]
algumas_ras = m[m["localidade"].isin([5330, 5320])]

print(len(adultos), "adultos")

print("3a.", len(m[m["idade_calculada"] >= 60]))
print("3b.", len(adultos[adultos["escolaridade"] == 7]))

contador = 0
for idade in m["idade_calculada"]:
    if idade >= 60:
        contador += 1
print("3c.", contador)

print("\nEtapa 4")
print(adultos["escolaridade_txt"].value_counts())

renda_ra = adultos.groupby("localidade")["renda_ind"].mean().sort_values(ascending=False)
print(renda_ra.head(5))

resumo = adultos.groupby("localidade").agg(
    moradores=("renda_ind", "size"),
    renda_media=("renda_ind", "mean"),
    renda_mediana=("renda_ind", "median"),
)
print(resumo)

print("4a.", pd.crosstab(adultos["genero_txt"], adultos["escolaridade_txt"]).to_string())
print("4b.", adultos.groupby("escolaridade_txt")["renda_ind"].mean())
print("4c. média:", adultos["renda_ind"].mean(), "mediana:", adultos["renda_ind"].median())

soma = {}
cont = {}
for esc, renda in zip(adultos["escolaridade_txt"], adultos["renda_ind"]):
    if not pd.isna(renda):
        soma[esc] = soma.get(esc, 0) + renda
        cont[esc] = cont.get(esc, 0) + 1
for esc in soma:
    print("4d.", esc, soma[esc] / cont[esc])

print("\nEtapa 5")
pop_ra = m.groupby("localidade")["peso_mor"].sum().sort_values(ascending=False)
print(pop_ra.round(0))

r = adultos.dropna(subset=["renda_ind"])
media_pond = (r["renda_ind"] * r["peso_mor"]).sum() / r["peso_mor"].sum()
print(f"Renda média ponderada: R$ {media_pond:.2f}")

print(f"5a. Renda média simples: R$ {r['renda_ind'].mean():.2f}")


def media_ponderada(df, coluna, peso):
    df = df.dropna(subset=[coluna])
    return (df[coluna] * df[peso]).sum() / df[peso].sum()


renda_pond_ra = r.groupby("localidade").apply(media_ponderada, "renda_ind", "peso_mor", include_groups=False)
print("5b.", renda_pond_ra.sort_values(ascending=False))

pct_sup = adultos[adultos["escolaridade"] == 7]["peso_mor"].sum() / adultos["peso_mor"].sum() * 100
print(f"5c. {pct_sup:.1f}%")

print("\nEtapa 6")
CHAVE = "A01nficha"

comum = set(mor.columns) & set(dom.columns)
print("Colunas em comum:", comum)

junto = mor.merge(dom, on=CHAVE, how="left", validate="many_to_one")
print(mor.shape, dom.shape, junto.shape)

print("6b.", len(junto) == len(mor))

junto["renda_ind"] = junto["renda_ind"].replace([99999, 88888], np.nan)
junto["faixa_renda"] = pd.cut(junto["renda_ind"], bins=[-1, 0, 1412, 2824, 5648, np.inf])
print("6c.", junto.groupby("faixa_renda", observed=True)["A01npessoas"].mean())

print("\nEtapa 7")
resumo.to_excel(PASTA + "resumo_prática25nov2026.xlsx")
m.to_csv(PASTA + "moradores_limpo_prática25nov2026.csv", sep=";", decimal=",", index=False, encoding="utf-8-sig")

resultado = pd.DataFrame({
    "populacao_estimada": pop_ra,
    "renda_media_ponderada": renda_pond_ra,
    "pct_superior_completo": adultos[adultos["escolaridade"] == 7].groupby("localidade")["peso_mor"].sum()
    .reindex(pop_ra.index, fill_value=0) / adultos.groupby("localidade")["peso_mor"].sum() * 100,
})
resultado.to_excel(PASTA + "resultado_prática25nov2026.xlsx")
print("7a.", resultado.sort_values("renda_media_ponderada", ascending=False))
