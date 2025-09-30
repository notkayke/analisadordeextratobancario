import pandas as pd
import matplotlib.pyplot as plt

# Criar dataset fictício de transações
data = {
    "Data": pd.date_range("2025-01-01", periods=10, freq="D"),
    "Descrição": [
        "Salário", "Mercado", "Netflix", "Restaurante", "Aluguel",
        "Uber", "Farmácia", "Depósito", "Compras Online", "Academia"
    ],
    "Categoria": [
        "Receita", "Alimentação", "Lazer", "Alimentação", "Moradia",
        "Transporte", "Saúde", "Receita", "Compras", "Saúde"
    ],
    "Valor": [
        5000, -450, -50, -120, -1500,
        -35, -200, 1000, -300, -100
    ]
}

# Criar DataFrame
df = pd.DataFrame(data)

# Calcular saldo acumulado
df["Saldo"] = df["Valor"].cumsum()

print("📊 Extrato bancário:")
print(df)

# Relatórios
saldo_final = df["Saldo"].iloc[-1]
total_entradas = df[df["Valor"] > 0]["Valor"].sum()
total_saidas = df[df["Valor"] < 0]["Valor"].sum()

print("\n💰 Resumo Financeiro:")
print(f"Saldo final: R$ {saldo_final:.2f}")
print(f"Total de entradas: R$ {total_entradas:.2f}")
print(f"Total de saídas: R$ {total_saidas:.2f}")

# 📈 Gráfico: evolução do saldo
plt.figure(figsize=(8, 4))
plt.plot(df["Data"], df["Saldo"], marker="o", linestyle="-", color="blue")
plt.title("Evolução do Saldo")
plt.xlabel("Data")
plt.ylabel("Saldo (R$)")
plt.grid(True)
plt.show()

# 🥧 Gráfico: distribuição dos gastos
gastos_por_categoria = df[df["Valor"] < 0].groupby("Categoria")["Valor"].sum()

plt.figure(figsize=(6, 6))
plt.pie(gastos_por_categoria, labels=gastos_por_categoria.index, autopct="%1.1f%%")
plt.title("Distribuição de Gastos por Categoria")
plt.show()
