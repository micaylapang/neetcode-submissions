class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # O(n2), inefficient 
        # result = [0] * len(temperatures)
        # changes = [0] * len(temperatures)
        # for i in range(len(temperatures) - 1): 
        #     changes[i] = temperatures[i + 1] - temperatures[i]
        # for i in range(len(changes)): 
        #     net = 0 
        #     p = i 
        #     while net <= 0 and p < len(changes): 
        #         net += changes[p]
        #         p += 1 
        #     if p == len(changes) and net <= 0: 
        #         result[i] = 0 
        #     else: 
        #         result[i] = p - i 
        # return result
        # stack, optimal 
        result = [0] * len(temperatures)
        stack = [] # non increasing stack: largest at bottom, smallest at top 
        for i, tmp in enumerate(temperatures): 
            if i == 0 or tmp <= stack[-1][0]: 
                stack.append((tmp, i))
            else: 
                while stack and tmp > stack[-1][0]: 
                    tmp1, i1 = stack.pop() 
                    dif = i - i1
                    result[i1] = dif 
                stack.append((tmp, i))
        return result 

