def prefijoLargo(array):

    prefijo = array[0]

    for i in range(1, len(array)):

        while not array[i].startswith(prefijo):
            prefijo = prefijo[:-1]

            if not prefijo:
                return ""
    
    return prefijo



print(prefijoLargo(["flower","flow","flight"]))