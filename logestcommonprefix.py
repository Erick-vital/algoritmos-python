
"""
este problema usa la tecnica llamada horizontal scanning
"""
def longestCommonPrefix(strs):
    """
    Encuentra el prefijo común más largo entre un array de strings.
    """
    # Caso base: si la lista está vacía, no hay prefijo común.
    if not strs:
        return ""
    
    # 1. Asignar el primer string como el prefijo inicial (el candidato más largo)
    prefix = strs[0]
    
    # 2. Iterar sobre el resto de los strings de la lista
    for i in range(1, len(strs)):
        current_string = strs[i]
        
        # 3. Mientras el prefijo actual no sea un prefijo de la cadena actual:
        #    a) Reducir el prefijo en un carácter (quitar el último carácter)
        #    b) Si el prefijo se vuelve una cadena vacía, significa que no hay
        #       prefijo común en absoluto, por lo que podemos retornar "".
        while not strs[i.startswith(prefix)]:
            prefix = prefix[:-1]  # Reduce el prefijo
            if not prefix:
                return ""
                
    # 4. Después de revisar todos los strings, el valor restante de 'prefix'
    #    es el prefijo común más largo.
    return prefix

print(longestCommonPrefix(["flower","flow","flight"]))