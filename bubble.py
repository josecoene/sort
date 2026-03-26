import random
import time

#tamanho = random.randint(1, 10000)

#lista = [random.randint(1, 10000) for _ in range(tamanho)]

def bubble(lista):
    random.shuffle(lista)
    inicio = time.time()
    for i in range(len(lista)):
        for j in range(len(lista)-1):
            if lista[j] > lista[j+1]:
                aux = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = aux
    fim = time.time()
    tempo_gasto = fim - inicio
    return tempo_gasto

#print(f"Lista ordenada: {bubble(lista)}")
