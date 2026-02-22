"""
Simulação, limpeza e análise de dados de vendas
Autor: Juliana
Descrição:
Este script cria um dataset fictício de vendas, realiza limpeza
dos dados e executa análises básicas.
"""

# =============================
# Importação das bibliotecas
# =============================
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# =============================
# 1. Criar dataset simulado
# =============================

np.random.seed(42)

produtos = ["Notebook", "Mouse", "Teclado", "Monitor", "Headset"]
categorias = ["Eletrônicos", "Acessórios"]

dados = []

data_inicio = datetime(2023, 1, 1)
data_fim = datetime(2023, 12, 31)

for i in range(50):
    data = data_inicio + timedelta(
        days=random.randint(0, (data_fim - data_inicio).days)
    )

    produto = random.choice(produtos)

    dados.append([
        i + 1,
        data,
        produto,
        random.choice(categorias),
        random.randint(1, 10),
        round(random.uniform(50, 3000), 2)
    ])

df = pd.DataFrame(
    dados,
    columns=["ID", "Data", "Produto", "Categoria", "Quantidade", "Preco"]
)

# =============================
# 2. Inserir problemas (simular dados reais)
# =============================

df.loc[5, "Preco"] = np.nan  # valor faltante
df = pd.concat([df, df.iloc[[0]]])  # duplicata

# =============================
# 3. Limpeza dos dados
# =============================

# remover duplicatas
df = df.drop_duplicates()

# tratar valores faltantes
df["Preco"] = df["Preco"].fillna(df["Preco"].mean())

# converter tipos
df["Data"] = pd.to_datetime(df["Data"])

# =============================
# 4. Salvar dataset limpo
# =============================

df.to_csv("data_clean.csv", index=False)

# =============================
# 5. Análises
# =============================

df["Total_Venda"] = df["Quantidade"] * df["Preco"]

vendas_por_produto = df.groupby("Produto")["Total_Venda"].sum()

print("\nTotal de vendas por produto:")
print(vendas_por_produto)

produto_mais_vendido = vendas_por_produto.idxmax()

print(f"\nProduto com maior venda total: {produto_mais_vendido}")