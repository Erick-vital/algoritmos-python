"""
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.

 

Example 1:

Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
"""
def two_sum_hashmap_clasico(nums, target):
    """
    Encuentra los índices de Two Sum usando un Mapa Hash (Diccionario) 
    e iterando solo sobre los índices (O(n)).
    """
    
    # El diccionario almacena {valor: indice}
    mapa_vistos = {}
    
    # Iteramos sobre los índices de la lista
    for i in range(len(nums)):
        
        # 1. Obtenemos el valor actual usando el índice i
        num = nums[i]
        
        # 2. Calculamos el complemento necesario
        complemento = target - num
        
        # 3. Verificamos si el complemento ya está en nuestro mapa_vistos
        if complemento in mapa_vistos:
            # ¡Encontrado! Retornamos el índice del complemento (del mapa)
            # y el índice actual (i)
            return [mapa_vistos[complemento], i]
        
        # 4. Si no se encuentra, añadimos el número actual y su índice al mapa
        # para que esté disponible para futuras verificaciones
        mapa_vistos[num] = i

# Ejemplo de uso:
nums_ejemplo = [10, 3, 7, 5]
target_ejemplo = 15

indices_resultado = two_sum_hashmap_clasico(nums_ejemplo, target_ejemplo)
print(f"Los índices que suman 15 son: {indices_resultado}") 
# Salida: Los índices que suman 15 son: [1, 3] (3 en índice 1, 5 en índice 3)