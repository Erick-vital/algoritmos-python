"""
El problema Maximum Sum Subarray of Size K (Subarreglo de Suma Máxima de Tamaño K).
Imagina que tienes un arreglo de números (pueden ser positivos y negativos)
 y un número entero $K$. 
 El objetivo es encontrar la suma más alta posible de cualquier subarreglo contiguo que tenga
   exactamente $K$ elementos.1. 
   Un Ejemplo PrácticoSupongamos que tenemos el siguiente arreglo y un tamaño $K = 3$:
   Arreglo: [2, 1, 5, 1, 3, 2]
   K: 3
"""

def max_sum_subarray(arr, k):
    if len(arr) < k:
        return 0
    
    max_sum = 0
    window_sum = 0
    
    # 1. Sumar los primeros 'K' elementos para crear la ventana inicial
    for i in range(k):
        window_sum += arr[i]
    
    max_sum = window_sum
    
    # 2. Deslizar la ventana por el resto del arreglo
    for i in range(k, len(arr)):
        # Sumamos el que entra y restamos el que sale
        window_sum += arr[i] - arr[i - k]
        # Guardamos el valor más alto encontrado
        max_sum = max(max_sum, window_sum)
        
    return max_sum

print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))