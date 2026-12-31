class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # brute force:
        # maxarea = 0 
        # n = len(heights)
        # for i1 in range(n): 
        #     for i2 in range(i1+1, n): 
        #         w = i2 - i1 
        #         h = min(heights[i1], heights[i2])
        #         area = w * h 
        #         maxarea = max(area, maxarea)
        # return maxarea 
        # two pointers
        maxarea = 0 
        l = 0 
        r = len(heights) - 1 
        #shift pointer of min height in bc index only decr, therefore area can only decr
        while l < r : 
            area = (r - l) * min(heights[l], heights[r])
            maxarea = max(area, maxarea)
            if heights[l] > heights[r]: 
                r -= 1 
            else: 
                l += 1
        return maxarea 
