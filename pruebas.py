def norepetido(cadena):

    vistos = {}

    for i in range(len(cadena) ):

        if cadena[i] in vistos:
            vistos[cadena[i]] += 1 
        else:
            vistos[cadena[i]] = 1
    
    for i in range(len(cadena)):
        if cadena[i] in vistos and vistos[cadena[i]] == 1:
            return i
    
    return -1
    





print(norepetido("leetcode"))