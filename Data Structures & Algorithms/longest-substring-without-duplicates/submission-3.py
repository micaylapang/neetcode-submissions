class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s: 
            return 0 
        maxl = 1 
        l = 0 
        r = 1 
        seen = set()
        seen.add(s[l])
        while r < len(s): 
            if s[r] in seen: 
            # if len(set(s[l:r+1])) != len(s[l:r+1]): #0(n2) since creating new set each time
                seen.remove(s[l])
                l += 1 
            else: 
                maxl = max(maxl, r - l + 1)
                seen.add(s[r])
                r += 1 
        return maxl 