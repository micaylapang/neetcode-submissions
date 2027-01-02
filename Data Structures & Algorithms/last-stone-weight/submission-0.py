class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-x for x in stones]
        heapq.heapify(heap) # max heap 
        while len(heap) > 1: 
            y = -heapq.heappop(heap) #max 
            x = -heapq.heappop(heap)
            if x < y: 
                heapq.heappush(heap, x - y)
        return -heap[0] if heap else 0 