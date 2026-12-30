class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      indices = {} #hash map, keys = nums, vals = indices, name based of vals 
      for i, num in enumerate(nums): 
        dif = target - num 
        if dif in indices: 
            return sorted([i, indices[dif]])
        indices[num] = i 
    #loop thru nums, calculate dif from num to target and see if num exists in hash map (lookup O(1)) 
    # 0(n), O(N)




        