
def two_sum_hashmap_clasico(nums, target):
    """
    Encuentra los índices de Two Sum usando un Mapa Hash (Diccionario) 
    e iterando solo sobre los índices (O(n)).
    """
    
    # El diccionario almacena {valor: indice}
    mapa_vistos = {}

    for i in range(len(nums)):
        num_actual = nums[i]

        complemento = target - num_actual

        if complemento in  mapa_vistos:
            return [mapa_vistos[complemento], i]
        
        mapa_vistos[num_actual] = i
    

# Ejemplo de uso:
nums_ejemplo = [10, 3, 7, 5]
target_ejemplo = 15

indices_resultado = two_sum_hashmap_clasico(nums_ejemplo, target_ejemplo)
print(f"Los índices que suman 15 son: {indices_resultado}") 
