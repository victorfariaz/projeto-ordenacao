import pandas as pd
import matplotlib.pyplot as plt

# Carregar os resultados do CSV
dados = pd.read_csv("resultados.csv")

# Gráfico de Tempo
plt.figure(figsize=(8,6))
for algoritmo in dados["Algoritmo"].unique():
    subset = dados[dados["Algoritmo"] == algoritmo]
    plt.plot(subset["Tamanho da Lista"], subset["Tempo (s)"], marker="o", label=algoritmo)

plt.xlabel("Tamanho da Lista")
plt.ylabel("Tempo (s)")
plt.title("Comparação de Tempo de Execução")
plt.legend()
plt.grid(True)
plt.savefig("grafico_tempo.png")
plt.show()

# Gráfico de Memória
plt.figure(figsize=(8,6))
for algoritmo in dados["Algoritmo"].unique():
    subset = dados[dados["Algoritmo"] == algoritmo]
    plt.plot(subset["Tamanho da Lista"], subset["Memória (KB)"], marker="s", label=algoritmo)

plt.xlabel("Tamanho da Lista")
plt.ylabel("Memória (KB)")
plt.title("Comparação de Uso de Memória")
plt.legend()
plt.grid(True)
plt.savefig("grafico_memoria.png")
plt.show()
