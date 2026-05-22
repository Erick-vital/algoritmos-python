
def findTheDifference(s: str, t: str) -> str:
    
    conteo = {}
    cadena = s + t
    for i in cadena:
        conteo[i] = conteo.get(i, 0) + 1
    
    for i in conteo:
        if conteo[i] == 1:
            return i


print(findTheDifference("abcd", "abcde"))










