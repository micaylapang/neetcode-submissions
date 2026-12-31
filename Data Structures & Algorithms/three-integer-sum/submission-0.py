class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        trios = []
        #add triples to seen, build new triples
        # nums.sorted()
        # i = 0 
        # j = 1 
        # k = 2 
        # while i < j and j < k: 
        #     tot = nums[i] + nums[j] + nums[k] 
        #     if tot == 0: 
        #         trios.append([nums[i], nums[j], nums[k]])
        #     elif tot < 0: 
        #         k += 1 #out of bounds 
        #     else: 
        #         i -= 1

        # fix one number, then use two pointers
        nums.sort()
        res = []
        for i in range(len(nums)): 
            if nums[i] > 0: 
                break 
            if i > 0 and nums[i] == nums[i - 1]: 
                continue #skip prev duplicates, alr explored 
            l = i + 1 
            r = len(nums) - 1 
            while l < r : 
                tot = nums[i] + nums[l] + nums[r]
                if tot > 0: 
                    r -= 1 
                elif tot < 0: 
                    l += 1 
                else: 
                    res.append((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r: 
                        l += 1
        return res