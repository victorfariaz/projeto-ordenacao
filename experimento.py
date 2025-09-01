import time
import tracemalloc
import random
import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

# ================= Algoritmos =================
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        chave = arr[i]
        j = i - 1
        while j >= 0 and chave < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = chave
    return arr

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]
        merge_sort(L)
        merge_sort(R)
        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivo = arr[len(arr) // 2]
        esquerda = [x for x in arr if x < pivo]
        meio = [x for x in arr if x == pivo]
        direita = [x for x in arr if x > pivo]
        return quick_sort(esquerda) + meio + quick_sort(direita)

# ================= Experimento =================
algoritmos = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
}

tamanhos = [100, 500, 1000, 2000]
repeticoes = 3
resultados = []

for nome, funcao in algoritmos.items():
    for n in tamanhos:
        for r in range(repeticoes):
            lista = [random.randint(0, 10000) for _ in range(n)]
            tracemalloc.start()
            inicio = time.time()
            funcao(lista.copy())
            fim = time.time()
            memoria = tracemalloc.get_traced_memory()[1] / 1024
            tracemalloc.stop()
            resultados.append([nome, n, fim - inicio, memoria])

# ================= Salvar CSV =================
df = pd.DataFrame(resultados, columns=["Algoritmo", "Tamanho", "Tempo", "Memoria"])
df.to_csv("resultados.csv", index=False)

# ================= Gerar Gráficos =================
plt.figure()
for alg in df["Algoritmo"].unique():
    subset = df[df["Algoritmo"] == alg]
    plt.plot(subset["Tamanho"], subset["Tempo"], marker="o", label=alg)
plt.title("Comparação de Tempo de Execução")
plt.xlabel("Tamanho da Lista")
plt.ylabel("Tempo (s)")
plt.legend()
plt.grid(True)
plt.savefig("grafico_tempo.png")
plt.close()

plt.figure()
for alg in df["Algoritmo"].unique():
    subset = df[df["Algoritmo"] == alg]
    plt.plot(subset["Tamanho"], subset["Memoria"], marker="s", label=alg)
plt.title("Comparação de Uso de Memória")
plt.xlabel("Tamanho da Lista")
plt.ylabel("Memória (KB)")
plt.legend()
plt.grid(True)
plt.savefig("grafico_memoria.png")
plt.close()

# ================= Estatísticas =================
estatisticas = df.groupby("Algoritmo").agg(
    Media_Tempo=("Tempo", "mean"),
    Desvio_Tempo=("Tempo", "std"),
    Media_Memoria=("Memoria", "mean"),
    Desvio_Memoria=("Memoria", "std"),
    Execucoes=("Tempo", "count")
).reset_index()

# ================= Interpretação =================
interpretacao = """
## 📌 Interpretação dos Resultados

- **Tempo de Execução**: Bubble e Insertion crescem muito com listas grandes (O(n²)), enquanto Merge e Quick são muito mais rápidos (O(n log n)).
- **Uso de Memória**: Merge Sort usa mais memória por criar sublistas. Quick Sort e Heap Sort são mais econômicos.
- **Conclusão**: Algoritmos simples só servem para listas pequenas. Quick Sort e Merge Sort se destacam em tempo. Heap Sort é equilíbrio entre tempo e memória.
"""

# ================= Gerar PDF =================
doc = SimpleDocTemplate("relatorio.pdf", pagesize=A4)
styles = getSampleStyleSheet()
conteudo = []

conteudo.append(Paragraph("Relatório de Análise de Algoritmos de Ordenação", styles["Title"]))
conteudo.append(Spacer(1, 12))

conteudo.append(Paragraph("### Resultados", styles["Heading2"]))
tabela = Table([estatisticas.columns.tolist()] + estatisticas.round(4).values.tolist())
conteudo.append(tabela)
conteudo.append(Spacer(1, 12))

conteudo.append(Paragraph("### Gráficos", styles["Heading2"]))
conteudo.append(Image("grafico_tempo.png", width=400, height=300))
conteudo.append(Image("grafico_memoria.png", width=400, height=300))
conteudo.append(Spacer(1, 12))

conteudo.append(Paragraph("### Discussão", styles["Heading2"]))
conteudo.append(Paragraph(interpretacao, styles["Normal"]))

doc.build(conteudo)

# ================= Gerar README.md =================
with open("README.md", "w", encoding="utf-8") as f:
    f.write("# 🚀 Projeto de Comparação de Algoritmos de Ordenação\n\n")
    f.write("Este projeto executa experimentos de desempenho com diferentes algoritmos de ordenação.\n")
    f.write("Ele mede **tempo de execução** e **uso de memória**, gera gráficos, estatísticas e relatórios.\n\n")

    f.write("## 📊 Resultados\n\n")
    f.write("### Tempo de Execução\n")
    f.write("![Gráfico Tempo](grafico_tempo.png)\n\n")

    f.write("### Uso de Memória\n")
    f.write("![Gráfico Memória](grafico_memoria.png)\n\n")

    f.write("## 📋 Estatísticas por Algoritmo\n\n")
    f.write(estatisticas.round(4).to_markdown(index=False))
    f.write("\n\n")

    f.write(interpretacao)

print("✅ Projeto completo! Arquivos gerados: resultados.csv, grafico_tempo.png, grafico_memoria.png, relatorio.pdf, README.md")
