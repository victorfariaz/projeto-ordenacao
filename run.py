import time, random, psutil, os, pandas as pd, matplotlib.pyplot as plt
from algoritmos import bubble_sort, merge_sort, quick_sort

RESULTS_FILE = "results.csv"
PLOTS_DIR = "plots"
N = 10000   # tamanho da lista
REPS = 10   # número de repetições

def medir(algoritmo, nome):
    resultados = []
    for _ in range(REPS):
        lista = [random.randint(0, 100000) for _ in range(N)]
        processo = psutil.Process(os.getpid())

        inicio_cpu = processo.cpu_times()
        inicio_mem = processo.memory_info().rss
        inicio_tempo = time.time()

        if nome == "Bubble":
            comps, trocas = algoritmo(lista.copy())
        else:
            _, comps = algoritmo(lista.copy())
            trocas = 0

        fim_tempo = time.time()
        fim_cpu = processo.cpu_times()
        fim_mem = processo.memory_info().rss

        resultados.append({
            "algoritmo": nome,
            "tempo": fim_tempo - inicio_tempo,
            "comparacoes": comps,
            "trocas": trocas,
            "cpu_user": fim_cpu.user - inicio_cpu.user,
            "memoria_MB": (fim_mem - inicio_mem) / (1024*1024)
        })
    return resultados

def gerar_graficos(df):
    os.makedirs(PLOTS_DIR, exist_ok=True)
    for metrica in ["tempo", "comparacoes", "trocas", "cpu_user", "memoria_MB"]:
        plt.figure()
        df.groupby("algoritmo")[metrica].mean().plot(kind="bar")
        plt.ylabel(metrica)
        plt.title(f"Média de {metrica} por algoritmo")
        plt.savefig(os.path.join(PLOTS_DIR, f"{metrica}.png"))
        plt.close()

def main():
    resultados = []
    resultados.extend(medir(bubble_sort, "Bubble"))
    resultados.extend(medir(merge_sort, "Merge"))
    resultados.extend(medir(quick_sort, "Quick"))

    df = pd.DataFrame(resultados)
    df.to_csv(RESULTS_FILE, index=False)
    gerar_graficos(df)
    print("✅ Experimento concluído. Resultados em results.csv e gráficos em plots/.")

if __name__ == "__main__":
    main()
