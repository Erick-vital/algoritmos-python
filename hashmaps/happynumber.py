"""
Write an algorithm to determine if a number n is happy.

A happy number is a number defined by the following process:

* Starting with any positive integer, replace the number by the sum of the squares of its digits.
* Repeat the process until the number equals 1 (where it will stay), or it loops endlessly in a cycle which does not include 1.
* Those numbers for which this process ends in 1 are happy.
Return true if n is a happy number, and false if not.

 

Example 1:

Input: n = 19
Output: true
Explanation:
12 + 92 = 82
82 + 22 = 68
62 + 82 = 100
12 + 02 + 02 = 1
Example 2:

Input: n = 2
Output: false
 """

def isHappy(n: int) -> bool:
    """
    Determina si un número n es un 'Happy Number'.
    :param n: Entero positivo
    :return: True si es feliz, False si no
    """
    
    # Usamos un set (conjunto) para guardar los números que ya visitamos.
    # Esto es crucial para detectar ciclos infinitos.
    visitados = set()
    
    while n != 1:
        # Si ya vimos este número antes, estamos atrapados en un ciclo
        if n in visitados:
            return False
        
        # Agregamos el número actual a visitados
        visitados.add(n)
        
        # Calculamos la suma de los cuadrados de los dígitos
        # Forma matemática (más eficiente que convertir a string):
        suma_cuadrados = 0
        while n > 0:
            digito = n % 10         # Obtener el último dígito
            suma_cuadrados += digito ** 2
            n = n // 10             # Eliminar el último dígito
            
        # Actualizamos n con el nuevo valor
        n = suma_cuadrados
        
        # Opcional: Imprimir el paso para ver el proceso (como en el ejemplo)
        # print(f"Nuevo valor: {n}")
        
    return True

# --- Pruebas del código ---
if __name__ == "__main__":
    # Caso 1: 19 (Debe ser True)
    n1 = 19
    print(f"¿Es {n1} un número feliz? {isHappy(n1)}")
    
    # Caso 2: 2 (Debe ser False)
    # El ciclo del 2 es: 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4...
    n2 = 2
    print(f"¿Es {n2} un número feliz? {isHappy(n2)}")
    
    # Caso 3: 7 (Debe ser True)
    n3 = 7
    print(f"¿Es {n3} un número feliz? {isHappy(n3)}")
