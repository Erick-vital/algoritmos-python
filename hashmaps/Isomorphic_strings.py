"""
Given two strings s and t, determine if they are isomorphic.

Two strings s and t are isomorphic if the characters in s can be replaced to get t.

All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters may map to the same character, but a character may map to itself.

 

Example 1:

Input: s = "egg", t = "add"

Output: true

Explanation:

The strings s and t can be made identical by:

Mapping 'e' to 'a'.
Mapping 'g' to 'd'
"""
def isIsomorphic(s: str, t: str) -> bool:
    # Diccionarios para mapeo bidireccional
    map_s_t = {}
    map_t_s = {}
    
    # Usamos zip para no lidiar con índices [i] visualmente sucios
    for c1, c2 in zip(s, t):
        
        # 1. ¿Ya registramos c1?
        if c1 in map_s_t:
            # Si sí, TIENE que coincidir con el c2 actual
            if map_s_t[c1] != c2:
                return False
        
        # 2. ¿Ya registramos c2?
        elif c2 in map_t_s:
            # Si c2 ya está usado por otra letra (y no entramos al if de arriba)
            # significa que hay conflicto de unicidad.
            if map_t_s[c2] != c1:
                return False
        
        # 3. Caso Nuevo: Nadie conoce a nadie, los presentamos.
        else:
            map_s_t[c1] = c2
            map_t_s[c2] = c1
            
    return True

print("caso uno", isIsomorphic("add", "egg"))
print("caso 2", isIsomorphic("foo", "bar"))
print("caso 3", isIsomorphic("ab", "cc"))