"""
El problema "Container With Most Water" (Contenedor con más agua) es un clásico de la programación y las entrevistas técnicas (muy popular en LeetCode).

Aquí te explico de qué trata, la lógica para resolverlo y por qué la solución óptima es tan elegante.

1. El Planteamiento del Problema
Imagina que tienes un gráfico de barras. Se te da un arreglo de números enteros, por ejemplo: height = [1, 8, 6, 2, 5, 4, 8, 3, 7]. Cada número representa la altura de una línea vertical dibujada en esa posición (índice).

El objetivo es encontrar dos líneas que, junto con el eje X, formen un contenedor que pueda almacenar la mayor cantidad de agua posible.
"""

def maxArea(height):
    izq = 0
    der = len(height) - 1
    max_agua = 0
    
    while izq < der:
        # Calcular el área actual
        ancho = der - izq
        alto = min(height[izq], height[der])
        area_actual = ancho * alto
        
        # Actualizar el máximo si encontramos uno mayor
        max_agua = max(max_agua, area_actual)
        
        # Mover el puntero de la barra más baja
        if height[izq] < height[der]:
            izq += 1
        else:
            der -= 1
            
    return max_agua

print(maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))