import bubble, random, merge, selection, insertion


tamanho = random.randint(1, 100000)

lista = [random.randint(1, 10000) for _ in range(tamanho)]

tempo_bubble = bubble.bubble(lista)
tempo_merge = merge.tempo(lista)
tempo_insertion = insertion.insertion(lista)
tempo_selection = selection.selection(lista)

print(f"Tempo gasto para ordenar a lista usando Bubble Sort: {tempo_bubble:.6f} segundos")
print(f"Tempo gasto para ordenar a lista usando Merge Sort: {tempo_merge:.6f} segundos")
print(f"Tempo gasto para ordenar a lista usando Insertion Sort: {tempo_insertion:.6f} segundos")
print(f"Tempo gasto para ordenar a lista usando Selection Sort: {tempo_selection:.6f} segundos")