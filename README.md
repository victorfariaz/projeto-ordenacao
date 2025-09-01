# 🚀 Projeto de Comparação de Algoritmos de Ordenação

Este projeto executa experimentos de desempenho com diferentes algoritmos de ordenação.
Ele mede **tempo de execução** e **uso de memória**, gera gráficos, estatísticas e relatórios.

## 📊 Resultados

### Tempo de Execução
![Gráfico Tempo](grafico_tempo.png)

### Uso de Memória
![Gráfico Memória](grafico_memoria.png)

## 📋 Estatísticas por Algoritmo

| Algoritmo      |   Media_Tempo |   Desvio_Tempo |   Media_Memoria |   Desvio_Memoria |   Execucoes |
|:---------------|--------------:|---------------:|----------------:|-----------------:|------------:|
| Bubble Sort    |        0.6505 |         0.9137 |          7.2959 |           5.8552 |          12 |
| Insertion Sort |        0.2543 |         0.3479 |          7.1924 |           5.816  |          12 |
| Merge Sort     |        0.0052 |         0.0062 |         21.1426 |          17.4202 |          12 |
| Quick Sort     |        0.0045 |         0.0036 |         44.7715 |          37.1005 |          12 |


## 📌 Interpretação dos Resultados

- **Tempo de Execução**: Bubble e Insertion crescem muito com listas grandes (O(n²)), enquanto Merge e Quick são muito mais rápidos (O(n log n)).
- **Uso de Memória**: Merge Sort usa mais memória por criar sublistas. Quick Sort e Heap Sort são mais econômicos.
- **Conclusão**: Algoritmos simples só servem para listas pequenas. Quick Sort e Merge Sort se destacam em tempo. Heap Sort é equilíbrio entre tempo e memória.
