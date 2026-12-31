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
        l = 0 
        r = len(s) - 1 
        while l < r: 
            # for each pass, either cut off non valids or check eql 
            if not s[l].isalnum():
                l += 1
            elif not s[r].isalnum():
                r -= 1
            else:
                if s[l].lower() != s[r].lower():
                    return False
                l += 1
                r -= 1
        return True 