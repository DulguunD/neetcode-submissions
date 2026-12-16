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
            if x == 0:
                distance = y
            elif y == 0:
                distance = x
            else:
                distance = (math.sqrt(x**2 + y**2))
                # print(f"distance: {distance} for {x, y}")
            pt = PrioritizedItem(distance, (x, y))
            distances.append(pt)
        # print(f"Before truncating: {distances}\n")
        heapq.heapify_max(distances)
        while len(distances) > k:
            heapq.heappop_max(distances)
        # distances = distances[:k]
        # print(f"Distances: {distances}")

        coordinates = []
        for pt in distances:
            coordinates.append(pt.item)
        return coordinates


        