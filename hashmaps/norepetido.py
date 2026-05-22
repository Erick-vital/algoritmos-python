"""
Planteamiento:
Dada una cadena de texto (string), como por ejemplo "abacabad", 
encuentra el índice del primer carácter que no se repite en la cadena. 
Si todos los caracteres se repiten al menos una vez, debes retornar $-1$.
"""

def no_se_repite(cadena):

    diccionario = {}
    for i in range(len(cadena)):
        if cadena[i] in diccionario:
            diccionario[cadena[i]] += 1
        else:
            diccionario[cadena[i]] = 1
    
    contador =0
    for i in diccionario:
        if diccionario[i] == 1:
            for j in (cadena):
                if j == i:
                    return contador
                contador +=1


        
    

print(no_se_repite("leetcode"))