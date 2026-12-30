class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums: 
            if num in seen:
                return True
            else: 
                seen.add(num)
        return False         

        # sett = set(nums)
        # if len(nums) == len(sett): 
        #     return False 
        # return True
        # return len(nums) != len(set(nums))
        