from collections import defaultdict
from typing import List

def groupAnagrams(strs: List[str]) -> List[List[str]]:
    # 1. Initialize a hash map where the default value is a list.
    #    Key: Sorted string (the canonical form/pattern)
    #    Value: List of original strings (the anagrams)
    anagram_groups = defaultdict(list)

    for s in strs:
        # 2. Get the canonical key: Sort the characters of the current string 's'.
        #    Example: "eat" -> ['e', 'a', 't'] -> "aet"
        #    Example: "tea" -> ['t', 'e', 'a'] -> "aet"
        #    The sorted list of characters is joined back into a string to be used as the key.
        key = "".join(sorted(s))

        # 3. Append the original string 's' to the list associated with this key.
        anagram_groups[key].append(s)

    # 4. The result is the list of all the values (the lists of anagrams) from the hash map.
    return list(anagram_groups.values())

# --- Examples ---

# Example 1:
strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
output1 = groupAnagrams(strs1)
print(f"Input: {strs1}")
print(f"Output: {output1}")
# Expected: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']] (Order may vary)

# Example 2:
strs2 = [""]
output2 = groupAnagrams(strs2)
print(f"Input: {strs2}")
print(f"Output: {output2}")
# Expected: [['']]