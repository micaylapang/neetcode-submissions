class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #hash map: element --> freq, sort by descending freq, turn to array, return top k vals
        count = Counter(nums) 
        return sorted(count, key=count.get, reverse=True)[:k]



        