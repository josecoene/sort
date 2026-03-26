import time

def insertion(lista):
    inicio = time.time()
    for i in range(1, len(lista)):
        chave = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > chave:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = chave
    fim = time.time()
    tempo_gasto = fim - inicio

    return tempo_gasto