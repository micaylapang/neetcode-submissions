class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #handle each case: 
        # output = [0]*len(nums)
        # if nums.count(0) > 1: 
        #     return output
        # elif nums.count(0) == 1: 
        #     i = nums.index(0)
        #     p = math.prod(n for n in nums if n != 0)
        #     output[i] = p 
        # else: 
        #     p = math.prod(nums)
        #     output = [p//n for n in nums]
        # return output
    #prefix suffix method:
        # n = len(nums)
        # prefix, suffix, res = [1] * n, [1] * n, [1] * n 
        # for i in range(1, len(nums)): 
        #     prefix[i] = prefix[i-1] * nums[i-1]
        # for i in range(len(nums) - 2, -1, -1): 
        #     suffix[i] = suffix[i+1] * nums[i + 1]
        # for i in range(len(nums)):
        #     res[i] = prefix[i] * suffix[i]
        # return res
    # only one array: O(1) space 
        res = [1] * len(nums) 
        prefix, suffix = 1, 1
        for i in range((len(nums))): 
            res[i] = prefix 
            prefix *= nums[i]
        for i in range(len(nums) - 1, -1, -1): 
            res[i] *= suffix
            suffix *= nums[i]
        return res


