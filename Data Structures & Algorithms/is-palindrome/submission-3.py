class Solution:
    def isPalindrome(self, s: str) -> bool:
        #recursive, check outer letters, feed inner part
        s = "".join(c for c in s if c.isalnum())
        if len(s) < 2: 
            return True  
        if s[0].lower() == s[-1].lower(): 
            return self.isPalindrome(s[1:-1])
        return False