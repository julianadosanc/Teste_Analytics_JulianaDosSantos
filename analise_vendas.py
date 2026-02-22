# ===============================
# ANÁLISE EXPLORATÓRIA
# ===============================

import pandas as pd
import matplotlib.pyplot as plt

# carregar dados limpos
df = pd.read_csv("data_clean.csv")

df["Data"] = pd.to_datetime(df["Data"])

# criar coluna de mês
df["Mes"] = df["Data"].dt.to_period("M")

# calcular vendas mensais
vendas_mensais = (
    df.groupby("Mes")
    .apply(lambda x: (x["Quantidade"] * x["Preço"]).sum())
)

# gráfico de linha
plt.figure()
vendas_mensais.plot(kind="line", marker="o")

plt.title("Tendência de Vendas Mensais - 2023")
plt.xlabel("Mês")
plt.ylabel("Total de Vendas")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()