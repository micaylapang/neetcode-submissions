class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sortednums = sorted((num, i) for i, num in enumerate(nums))
        i, j = 0, len(nums) - 1 
        while i < j:
            twosum = sortednums[i][0] + sortednums[j][0]
            if twosum == target:
                return sorted([sortednums[i][1], sortednums[j][1]])
            elif twosum < target:
                i += 1
            else:
                j -= 1
        return []




        