def bubblesort(lista):

    for i in  range (len(lista) - 1):
        for j in lista:
            if lista[i] > lista[i +1]:
                swap = lista[i+ 1]
                lista[i+1] = lista[i]
                lista[i] = swap
                
    
    print(lista)
    return lista


bubblesort([1, 5, 3, 4, 9, 6])