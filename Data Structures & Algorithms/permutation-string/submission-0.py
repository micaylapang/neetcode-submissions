class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # true if s2 contains permutation of s1 
        # sliding window 
        s1fqs = Counter(s1) 
        n = len(s1)
        l = 0 
        r = n - 1 
        s2fqs = Counter(s2[l:n - 1])
        while r < len(s2): 
            s2fqs[s2[r]] += 1 
            if s1fqs == s2fqs: 
                return True 
            s2fqs[s2[l]] -= 1 
            l += 1 
            r += 1 
        return False 



        