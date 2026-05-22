"""
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

 

Example 1:

Input: s = "anagram", t = "nagaram"

Output: true

Example 2:

Input: s = "rat", t = "car"

Output: false
"""

def is_valid(s, t):
    mapa1 = {}
    mapa2 = {}

    for i in s:
        mapa1[i] = mapa1.get(i, 0) + 1

    for i in t:
        mapa2[i] = mapa2.get(i, 0) + 1
    
    if mapa1 == mapa2:
        return True
    else:
        return False


print(is_valid("holaa", "aahol"))
