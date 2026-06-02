"""
Planteamiento:
Dada una cadena de texto (string), como por ejemplo "abacabad", 
encuentra el índice del primer carácter que no se repite en la cadena. 
Si todos los caracteres se repiten al menos una vez, debes retornar $-1$.
"""


def firstUniqChar(cadena: str) -> int:
    # Creamos el HashMap para almacenar las frecuencias
    frecuencias = {}
    
    # Primera pasada: Construir el HashMap de frecuencias
    for caracter in cadena:
        if caracter in frecuencias:
            frecuencias[caracter] += 1
        else:
            frecuencias[caracter] = 1
            
    # Segunda pasada: Encontrar el primer carácter con frecuencia igual a 1
    for indice in range(len(cadena)):
        caracter_actual = cadena[indice]
        if frecuencias[caracter_actual] == 1:
            return indice  # Retornamos el índice de inmediato
            
    # Si el bucle termina sin retornar, no hay caracteres únicos
    return -1

        
    

print(firstUniqChar("leetcode"))
print(firstUniqChar("abacabad"))