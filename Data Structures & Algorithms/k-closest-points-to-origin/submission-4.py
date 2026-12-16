import heapq
from dataclasses import dataclass, field

@dataclass(order=True)
class PrioritizedItem:
    priority: int
    item: Any = field(compare=False)

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []

        for (x, y) in points:
            distance = x**2 + y**2
            pt = PrioritizedItem(distance, (x, y))
            distances.append(pt)
        s = heapq.nsmallest(k, distances, key=None)
        coordinates = []
        for pt in s:
            coordinates.append(pt.item)
        return coordinates


        