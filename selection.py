import random
import time

def selection(lista):
    inicio = time.time()
    for i in range(len(lista)):
        min_i = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[min_i]:
                min_i = j
        temp = lista[i]
        lista[i] = lista[min_i]
        lista[min_i] = temp
    fim = time.time()
    tempo_gasto = fim - inicio
    return tempo_gasto