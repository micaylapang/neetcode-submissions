class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # # brute force 
        # longest = 0
        # for n in nums:
        #     v = n 
        #     l = 1 
        #     while v + 1 in nums: 
        #         l += 1 
        #         v += 1 
        #     if l > longest: 
        #         longest = l 
        # return longest 
        # sliding window , O (n log n) 
        # longest = 0 
        # left = 0 
        # arr = sorted(set(nums)) # sorting is time problem here 
        # if len(arr) == 1: 
        #     return 1 
        # for right in range(1, len(arr)): 
        #     if arr[right] != arr[right - 1] + 1: 
        #         left = right 
        #     l = right - left + 1 
        #     longest = max(longest, l)
        # return longest
        # using while loop: 
        seen = set(nums)
        longest = 0 
        for num in seen: 
            if num - 1 not in seen: # start of seq if no smaller num
                l = 1
                while num + l in seen: 
                    l += 1 
                longest = max(longest, l)
        return longest 

