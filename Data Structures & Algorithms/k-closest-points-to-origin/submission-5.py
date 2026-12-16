import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = []
        for (x, y) in points:
            dist = x**2 + y**2
            heapq.heappush(distance, (dist, (x, y)))
        s = heapq.nsmallest(k, distance, key=None)
        coordinates = []
        for pt in s:
            coordinates.append(pt[1])
        return coordinates


        