def lengthOfLongestSubstring(s: str) -> int:
    caracteres_vistos = set()
    izquierdo = 0
    max_longitud = 0

    # 'derecho' recorre cada índice y carácter de la cadena
    for derecho in range(len(s)):
        # Si el carácter ya está en el set, encogemos la ventana
        while s[derecho] in caracteres_vistos:
            caracteres_vistos.remove(s[izquierdo])
            izquierdo += 1
        
        # Añadimos el carácter actual al set
        caracteres_vistos.add(s[derecho])
        
        # Calculamos el tamaño actual de la ventana y actualizamos el máximo
        longitud_actual = derecho - izquierdo + 1
        max_longitud = max(max_longitud, longitud_actual)
        
    return max_longitud

# Ejemplos de prueba:
print(lengthOfLongestSubstring("abcabcbb"))  # Salida: 3 (subcadena: "abc")
print(lengthOfLongestSubstring("bbbbb"))     # Salida: 1 (subcadena: "b")
print(lengthOfLongestSubstring("pwwkew"))    # Salida: 3 (subcadena: "wke")