
def groupAnagrams(strs):
    # 1. Inicializamos un diccionario estándar vacío
    #    Clave: String ordenado (forma canónica)
    #    Valor: Lista de strings originales (anagramas)
    anagram_groups = {}

    for s in strs:
        # 2. Obtenemos la clave canónica ordenando los caracteres
        key = "".join(sorted(s))

        # 3. Si la clave no existe en el diccionario, la inicializamos con una lista vacía
        if key not in anagram_groups:
            anagram_groups[key] = []
        
        # Agregamos el string original a su grupo correspondiente
        anagram_groups[key].append(s)

    # 4. Retornamos la lista con todos los valores del diccionario
    return list(anagram_groups.values())

# --- Examples ---

# Example 1:
strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
output1 = groupAnagrams(strs1)
print(f"Input: {strs1}")
print(f"Output: {output1}")
# Expected: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']] (Order may vary)

# Example 2:
strs2 = [""]
output2 = groupAnagrams(strs2)
print(f"Input: {strs2}")
print(f"Output: {output2}")
# Expected: [['']]