class Solution:
    def isPalindrome(self, s: str) -> bool:
        #recursive, O(n2), very bad 
        # s = "".join(c for c in s if c.isalnum())
        # if len(s) < 2: 
        #     return True  
        # if s[0].lower() == s[-1].lower(): 
        #     return self.isPalindrome(s[1:-1])
        # return False
        #reverse O(n), O(n)
        # newStr = "".join(c.lower() for c in s if c.isalnum()) #On 
        # return newStr == newStr[::-1]
        # two pointer algorithm: one at start, one at end, move inward and check if equal 
        newS = "".join(c.lower() for c in s if c.isalnum())
        l = 0 
        r = len(newS) - 1 
        while l < r: 
            if newS[l].lower() != newS[r].lower(): 
                return False 
            l += 1 
            r -= 1 
        return True 