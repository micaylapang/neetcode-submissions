class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #hash map: element --> freq, sort by descending freq, turn to array, return top k vals
        count = Counter(nums) 
        sortedc = sorted(count, key=lambda x: -count[x]) #arr of tuples 
        return sortedc[:k]



        