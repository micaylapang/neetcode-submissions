from collections import Counter 
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        arrs = defaultdict(list) 
        for s in strs: # m , #strs
            key = [0] * 26 #frequency array 
            for ch in s: # n , length of s 
                key[ord(ch) - ord('a')] += 1 
            arrs[tuple(key)].append(s)
        return list(arrs.values())



            
    

