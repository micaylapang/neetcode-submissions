class Solution:
    def isValid(self, s: str) -> bool:
        #try palindrome : doesnt work !!!
        # s = s.replace("]", "[").replace("}", "{").replace(")", "(")
        # l = 0 
        # r = len(s) - 1 
        # while l < r : 
        #     if s[l] != s[r]: 
        #         return False 
        #     l += 1 
        #     r -= 1 
        # return True 
        valid = [('(', ')'), ('[', ']'), ('{', '}')]
        stack = []
        for ch in s: 
            if ch in '([{': 
                stack.append(ch)
            if ch in ')}]': 
                if stack: 
                    ch2 = stack.pop()
                else: 
                    return False
                if (ch2, ch) not in valid: 
                    return False 
        return True if not stack else False 
