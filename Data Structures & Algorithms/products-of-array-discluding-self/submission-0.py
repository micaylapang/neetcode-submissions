class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [0]*len(nums)
        if nums.count(0) > 1: 
            return output
        elif nums.count(0) == 1: 
            i = nums.index(0)
            copy = nums.copy()
            copy.pop(i)
            p = math.prod(copy)
            output[i] = p 
        else: 
            p = math.prod(nums)
            output = [p//n for n in nums]
        return output
