class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        lst = []
        for point in points: 
            x1, y1 = point[0], point[1] 
            d = x1 ** 2 + y1 ** 2
            lst.append([d, point])
        lst.sort(key=lambda x: x[0])
        return [x[1] for x in lst[:k]]
        