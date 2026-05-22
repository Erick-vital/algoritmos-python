def es_palindromo_con_bucle(palabra):
    # 1. Limpieza: Convertir a minúsculas y quitar espacios para una verificación robusta
    palabra_limpia = palabra.lower().replace(' ', '')
    
    # 2. Invertir con un bucle (como se mostró arriba)
    palabra_invertida = ""
    for caracter in palabra_limpia:
        palabra_invertida = caracter + palabra_invertida
        
    # 3. Comparar la palabra limpia con su versión invertida
    return palabra_limpia == palabra_invertida

# --- Ejemplos ---
print(f"¿ es palíndromo? {es_palindromo_con_bucle('hola')}")