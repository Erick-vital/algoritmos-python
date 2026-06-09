def bubblesort(lista):
    n = len(lista) -1

    for i in range(n):
        for j in range(n - i):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    return lista


print(bubblesort([1, 51, 3, 4, 9, 11, 99, 80, 150, 1000]))