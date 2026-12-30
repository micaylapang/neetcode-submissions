from collections import Counter 
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        arrs = defaultdict(list)
        for s in strs: 
            sorteds = "".join(sorted(s))
            arrs[sorteds].append(s) 
        return list(arrs.values())
        # arr = sorted(Counter(ana) for ana in strs)



            
    

