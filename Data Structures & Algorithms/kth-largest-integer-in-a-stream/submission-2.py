class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self._nums = nums
        self._k = k 

    def add(self, val: int) -> int:
        self._nums.append(val) 
        self._nums.sort()
        return self._nums[-self._k]
