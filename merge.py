import random
import time

#inicio = time.time()

#tamanho = random.randint(1, 10000)

#lista = [random.randint(1, 10000) for _ in range(tamanho)]

def merge(lista, inicio, meio, fim):
    esquerda = lista[inicio:meio + 1]
    direita = lista[meio + 1:fim + 1]

    i = j = 0
    k = inicio

    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            lista[k] = esquerda[i]
            i += 1
        else:
            lista[k] = direita[j]
            j += 1
        k += 1

    while i < len(esquerda):
        lista[k] = esquerda[i]
        i += 1
        k += 1

    while j < len(direita):
        lista[k] = direita[j]
        j += 1
        k += 1

def merge_sort(lista, inicio, fim):
    if inicio < fim:
        meio = (inicio + fim) // 2
        merge_sort(lista, inicio, meio)
        merge_sort(lista, meio + 1, fim)
        merge(lista, inicio, meio, fim)

    return lista


def tempo(lista):
    inicio = time.time()

    merge_sort(lista, 0, len(lista) - 1)

    fim = time.time()
    tempo_gasto = fim - inicio
    return tempo_gasto
