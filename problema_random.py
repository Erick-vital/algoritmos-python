import random


PROBLEMAS = {
    "Bubble Sort": {
        "descripcion": (
            "Implementa el algoritmo Bubble Sort para ordenar una lista de "
            "numeros de menor a mayor."
        ),
        "input": "[1, 5, 3, 4, 9, 6]",
        "output": "[1, 3, 4, 5, 6, 9]",
        "archivo": "bubblesort.py",
    },
    "Longest Common Prefix": {
        "descripcion": (
            "Dada una lista de strings, encuentra el prefijo comun mas largo. "
            "Si no existe un prefijo comun, retorna una cadena vacia."
        ),
        "input": '["flower", "flow", "flight"]',
        "output": '"fl"',
        "archivo": "logestcommonprefix.py",
    },
    "Palindromo simple": {
        "descripcion": (
            "Dada una palabra o frase, determina si es un palindromo al "
            "compararla con su version invertida."
        ),
        "input": '"radar"',
        "output": "True",
        "archivo": "palindromo.py",
    },
    "Roman to Integer": {
        "descripcion": (
            "Convierte un numero romano a entero usando los valores de sus "
            "simbolos."
        ),
        "input": '"XIV"',
        "output": "14",
        "archivo": "romanumbers.py",
    },
    "Valid Anagram": {
        "descripcion": (
            "Dadas dos cadenas s y t, determina si t es un anagrama de s. "
            "Ambas cadenas deben tener los mismos caracteres con la misma "
            "frecuencia."
        ),
        "input": 's = "anagram", t = "nagaram"',
        "output": "True",
        "archivo": "hashmaps/validAnagram.py",
    },
    "Two Sum con HashMap": {
        "descripcion": (
            "Dado un arreglo de enteros y un target, retorna los indices de "
            "los dos numeros que suman el target. No puedes usar el mismo "
            "elemento dos veces."
        ),
        "input": "nums = [2, 7, 11, 15], target = 9",
        "output": "[0, 1]",
        "archivo": "hashmaps/twosum.py",
    },
    "Primer caracter no repetido": {
        "descripcion": (
            "Dada una cadena, encuentra el indice del primer caracter que no "
            "se repite. Si todos se repiten, retorna -1."
        ),
        "input": '"leetcode"',
        "output": "0",
        "archivo": "hashmaps/norepetido.py",
    },
    "Isomorphic Strings": {
        "descripcion": (
            "Dadas dos cadenas s y t, determina si son isomorficas. Cada "
            "caracter de s debe poder mapearse a un unico caracter de t "
            "manteniendo el orden."
        ),
        "input": 's = "egg", t = "add"',
        "output": "True",
        "archivo": "hashmaps/Isomorphic_strings.py",
    },
    "Happy Number": {
        "descripcion": (
            "Determina si un numero es feliz. Reemplaza el numero por la suma "
            "de los cuadrados de sus digitos hasta llegar a 1 o detectar un "
            "ciclo."
        ),
        "input": "19",
        "output": "True",
        "archivo": "hashmaps/happynumber.py",
    },
    "Group Anagrams": {
        "descripcion": (
            "Dada una lista de strings, agrupa las palabras que son anagramas "
            "entre si."
        ),
        "input": '["eat", "tea", "tan", "ate", "nat", "bat"]',
        "output": '[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]',
        "archivo": "hashmaps/group_anagramas.py",
    },
    "Agrupar y filtrar usuarios por email": {
        "descripcion": (
            "Dada una lista de usuarios con user_id y email, crea un "
            "diccionario donde cada email duplicado tenga una lista con los "
            "IDs asociados."
        ),
        "input": (
            '[{"user_id": 1, "email": "alice@example.com"}, '
            '{"user_id": 2, "email": "bob@test.com"}, '
            '{"user_id": 3, "email": "alice@example.com"}]'
        ),
        "output": '{"alice@example.com": [1, 3]}',
        "archivo": "hashmaps/agruparyfiltrar.py",
    },
    "Two Sum con Two Pointers": {
        "descripcion": (
            "Dado un arreglo ordenado y un target, usa dos punteros para "
            "encontrar los indices de dos numeros que sumen el target."
        ),
        "input": "nums = [2, 7, 11, 15], target = 9",
        "output": "[0, 1]",
        "archivo": "twopointers/twosum.py",
    },
    "Valid Palindrome con Two Pointers": {
        "descripcion": (
            "Dada una cadena, determina si es palindromo usando dos punteros. "
            "La version completa debe ignorar mayusculas, espacios y "
            "caracteres no alfanumericos."
        ),
        "input": '"A man, a plan, a canal: Panama"',
        "output": "True",
        "archivo": "twopointers/palindromo.py",
    },
    "Container With Most Water": {
        "descripcion": (
            "Dado un arreglo de alturas, encuentra dos lineas que junto con "
            "el eje X formen el contenedor que pueda almacenar mas agua. Usa "
            "dos punteros para evaluar el area maxima."
        ),
        "input": "height = [1, 8, 6, 2, 5, 4, 8, 3, 7]",
        "output": "49",
        "archivo": "twopointers/contenedor_con_mas_agua.py",
    },
    "Maximum Sum Subarray of Size K": {
        "descripcion": (
            "Dado un arreglo de numeros y un entero k, encuentra la suma "
            "maxima de cualquier subarreglo contiguo que tenga exactamente "
            "k elementos usando ventana deslizante."
        ),
        "input": "arr = [2, 1, 5, 1, 3, 2], k = 3",
        "output": "9",
        "archivo": "slidingwindow/max_sub_array_of_k.py",
    },
    "Longest Substring Without Repeating Characters": {
        "descripcion": (
            "Dada una cadena, encuentra la longitud de la subcadena mas larga "
            "sin caracteres repetidos usando ventana deslizante."
        ),
        "input": '"abcabcbb"',
        "output": "3",
        "archivo": "slidingwindow/longest_sub_string.py",
    },
}


def mostrar_problema_random():
    titulo, datos = random.choice(list(PROBLEMAS.items()))

    print("=" * 60)
    print(f"Problema: {titulo}")
    print("=" * 60)
    print(f"Descripcion: {datos['descripcion']}")
    print()
    print("Ejemplo:")
    print(f"Input: {datos['input']}")
    print(f"Output: {datos['output']}")
    print()
    print(f"Referencia: {datos['archivo']}")


if __name__ == "__main__":
    mostrar_problema_random()
