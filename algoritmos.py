def bubble_sort(arr):
    n = len(arr)
    comparacoes, trocas = 0, 0
    for i in range(n):
        for j in range(0, n-i-1):
            comparacoes += 1
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                trocas += 1
    return comparacoes, trocas

def merge_sort(arr):
    comparacoes = 0
    def merge(left, right):
        nonlocal comparacoes
        resultado = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparacoes += 1
            if left[i] <= right[j]:
                resultado.append(left[i]); i += 1
            else:
                resultado.append(right[j]); j += 1
        resultado.extend(left[i:])
        resultado.extend(right[j:])
        return resultado

    if len(arr) <= 1:
        return arr, 0
    mid = len(arr)//2
    left, c1 = merge_sort(arr[:mid])
    right, c2 = merge_sort(arr[mid:])
    merged = merge(left, right)
    return merged, comparacoes + c1 + c2

def quick_sort(arr):
    comparacoes = 0
    def _quick_sort(lista):
        nonlocal comparacoes
        if len(lista) <= 1:
            return lista
        pivo = lista[len(lista)//2]
        menores, iguais, maiores = [], [], []
        for x in lista:
            comparacoes += 1
            if x < pivo: menores.append(x)
            elif x == pivo: iguais.append(x)
            else: maiores.append(x)
        return _quick_sort(menores) + iguais + _quick_sort(maiores)
    resultado = _quick_sort(arr)
    return resultado, comparacoes

