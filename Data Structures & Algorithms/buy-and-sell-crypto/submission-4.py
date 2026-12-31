class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # goal: find max dif 
        #maxp = 0 
        # minl = prices[0]
        # maxr = prices[-1]
        # l = 0 
        # r = len(prices) - 1
        # while l + 1 <= r - 1: 
        #     l += 1 
        #     r -= 1
        #     if prices[l] < minl: 
        #         minl = prices[l]
        #     if prices[r] > maxr: 
        #         maxr = prices[r]
        # profit = maxr - minl 
        # return profit if profit > 0 else 0

        # two pointers: 
        # l = 0 
        # r = 1 
        # maxp = 0 
        # while r < len(prices): 
        #     if prices[l] < prices[r]: 
        #         maxp = max(maxp, prices[r] - prices[l])
        #     else: 
        #         l = r  
        #     r += 1  
        # return maxp   
        # dynamic programming: 
        maxp = 0 
        minl = prices[0]
        for p in prices: 
            maxp = max(maxp, p - minl)
            minl = min(p, minl)
        return maxp
