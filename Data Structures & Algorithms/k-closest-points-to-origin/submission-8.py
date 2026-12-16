
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = []
        for (x, y) in points:
            dist = x**2 + y**2
            if len(distance)>=k:
                heapq.heappushpop_max(distance, (dist, (x, y)))
            else:
                heapq.heappush_max(distance, (dist, (x, y)))
        return [p[1] for p in distance]


        