"""
 Nota Importante: Para que esta estrategia funcione de manera eficiente (O(N)), el array 
 debe estar ORDENADO de menor a mayor.
 Si el array está desordenado, usar Punteros 
 te obligaría a ordenar primero (costo extra) o usar un HashMap.

 Example 1:

Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
"""

def find_target(array, target):

    l = 0
    r = len(array) -1

    suma = 0
    respuesta = []
    while l < r:
        suma = array[l] + array[r]

        if suma > target:
            r -= 1
        elif suma < target:
            l +=1
        elif suma == target:
            respuesta.append(l)
            respuesta.append(r)
            return respuesta
    


print(find_target([2, 7, 11, 15, 18, 20], 35))
