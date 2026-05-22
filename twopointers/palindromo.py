"""
A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.

 

Example 1:

Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
Example 2:

Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.
"""


def is_palindrome(s):
    L = 0
    R = len(s) - 1 # Es más estándar usar el índice real que -1
    
    # "Mientras L no haya cruzado a R"
    while L < R:
        if s[L] != s[R]:
            return False
        
        L += 1
        R -= 1
        
    return True


print(is_palindrome("rotomotor"))