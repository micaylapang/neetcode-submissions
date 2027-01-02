class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #sorted list 
        # lst = []
        # for point in points: 
        #     x1, y1 = point[0], point[1] 
        #     d = x1 ** 2 + y1 ** 2
        #     lst.append([d, point])
        # lst.sort(key=lambda x: x[0])
        # return [x[1] for x in lst[:k]]
       # simplified: 
        #points.sort(key=lambda p: p[0]**2 + p[1]**2) #sort based on dist, no need to calculate with new list 
        #return points[:k]
        # heap: 
        heap = [(x**2 + y**2, x,y) for x, y in points]
        heapq.heapify(heap)
        return [list(heapq.heappop(heap)[1:]) for _ in range(k)]
