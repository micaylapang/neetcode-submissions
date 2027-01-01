class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens: 
            if token in "+-/*": 
                v1 = int(stack.pop())
                v2 = int(stack.pop())
                op = token 
                if op == '*': 
                    v = v1 * v2 
                if op == '/': 
                    v = int(v2 / v1)
                if op == '+': 
                    v = v1 + v2 
                if op == '-': 
                    v = v2 - v1 
                stack.append(v)
            else: 
                stack.append(int(token))
        return stack.pop()




        