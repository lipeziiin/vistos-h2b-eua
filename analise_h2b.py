import pandas as pd
import matplotlib.pyplot as plt

AZUL = "#1F4E79"

# ---------- 1. Carregar a base ----------
df = pd.read_csv("us_dol_oflc_h2b.csv", low_memory=False)

# ---------- 2. Padronizar o resultado do pedido ----------
def classificar(texto):
    t = str(texto).lower()
    if "partial" in t:
        return "Parcialmente aprovado"
    if "certif" in t:
        return "Aprovado"
    if "denied" in t:
        return "Negado"
    if "withdrawn" in t:
        return "Retirado"
    if "rejected" in t:
        return "Rejeitado"
    return "Outro"

df["status"] = df["case_status"].apply(classificar)

# ---------- 3. Gráfico 1: pedidos por ano ----------
por_ano = df[df["year"] < 2026]["year"].value_counts().sort_index()

plt.figure(figsize=(10, 5))
plt.bar(por_ano.index, por_ano.values, color=AZUL)
plt.title("Pedidos de visto H-2B por ano (2008-2025)")
plt.xlabel("Ano")
plt.ylabel("Número de pedidos")
plt.xticks(por_ano.index, rotation=45)
plt.tight_layout()
plt.savefig("pedidos_por_ano.png", dpi=150)
plt.close()

# ---------- 4. Gráfico 2: taxa de aprovação por ano ----------
tabela = pd.crosstab(df["year"], df["status"], normalize="index") * 100
tabela = tabela[tabela.index < 2026]

plt.figure(figsize=(10, 5))
plt.plot(tabela.index, tabela["Aprovado"], marker="o",
         color=AZUL, label="Aprovado (pleno)")
plt.plot(tabela.index, tabela["Aprovado"] + tabela["Parcialmente aprovado"],
         marker="o", color="#85C1E9", label="Aprovado + parcial")
plt.title("Taxa de aprovação dos pedidos H-2B (% dos pedidos de cada ano)")
plt.xlabel("Ano")
plt.ylabel("% dos pedidos")
plt.xticks(tabela.index, rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("taxa_aprovacao.png", dpi=150)
plt.close()

# ---------- 5. Funções para gráficos de barras horizontais ----------
def barras(serie, titulo, arquivo):
    plt.figure(figsize=(11, 5))
    plt.barh(serie.index, serie.values, color=AZUL)
    plt.title(titulo)
    plt.xlabel("Número de pedidos")
    plt.tight_layout()
    plt.savefig(arquivo, dpi=150)
    plt.close()

# ---------- 6. Gráfico 3: estados ----------
top_estados = df["employer_state"].value_counts().head(10).sort_values()
barras(top_estados, "10 estados que mais pedem vistos H-2B", "top_estados.png")

# ---------- 7. Gráfico 4: ocupações ----------
top_ocup = df["soc_title"].dropna().value_counts().head(10).sort_values()
barras(top_ocup, "10 ocupações que mais pedem vistos H-2B", "top_ocupacoes.png")

print("Pronto! 4 gráficos salvos na pasta.")
