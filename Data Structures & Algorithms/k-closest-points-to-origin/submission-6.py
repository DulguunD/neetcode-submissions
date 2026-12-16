import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = []
        for (x, y) in points:
            dist = x**2 + y**2
            heapq.heappush(distance, (dist, (x, y)))
        coordinates = heapq.nsmallest(k, distance, key=None)
        return [p[1] for p in coordinates]


        