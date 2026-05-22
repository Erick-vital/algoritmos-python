users = [
    {"user_id": 1, "email": "alice@example.com"},
    {"user_id": 2, "email": "bob@test.com"},
    {"user_id": 3, "email": "alice@example.com"},
    {"user_id": 4, "email": "charlie@test.com"},
    {"user_id": 5, "email": "bob@test.com"},
    {"user_id": 6, "email": "bob@test.com"},
    {"user_id": 7, "email": "diana@example.com"}, 
]


"""
Tu objetivo es transformar una lista de diccionarios 
en un solo diccionario donde las claves (keys) son los 
emails y los valores (values) son listas de IDs. 
Además, según tu ejemplo de salida, parece que solo te interesan 
los emails que aparecen más de una vez (duplicados), ya que "Charlie" y "Diana" 
no aparecen en el resultado final.

expected output:
{

    "alice@example.com": [1, 3],

    "bob@test.com": [2, 5, 6]

}
"""

# 1. Crear un diccionario vacío para guardar los grupos
agrupados = {}

# 2. Recorrer la lista de usuarios
for user in users:
    email = user["email"]
    uid = user["user_id"]
    
    # Si el email no está en el diccionario, creamos una lista vacía
    if email not in agrupados:
        agrupados[email] = []
    
    # Agregamos el ID a la lista de ese email
    agrupados[email].append(uid)

# --- Hasta aquí tenemos a TODOS agrupados ---

# 3. Filtrar para obtener solo el resultado exacto que pediste
# (Solo emails con más de 1 ID)
resultado_final = {email: ids for email, ids in agrupados.items() if len(ids) > 1}

import json
print(json.dumps(resultado_final, indent=4))