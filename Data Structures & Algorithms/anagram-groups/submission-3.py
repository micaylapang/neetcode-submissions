from collections import Counter 
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        arrs = defaultdict(list) #mnlong
        for s in strs: # m 
            sorteds = tuple(sorted(Counter(s).items())) #sorted else random order
            arrs[sorteds].append(s) 
        return list(arrs.values())
        # key = tuple(sorted(Counter(s).items()))



            
    

