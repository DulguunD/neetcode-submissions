import heapq

class KthLargest:
    stream = []
    localK: int

    def __init__(self, k: int, nums: List[int]):
        heapq.heapify(nums)
        self.stream = nums[-k::]
        heapq.heapify(self.stream)
        # print(f"** After cutting: {self.stream}")
        self.localK = k
       
    def add(self, val: int) -> int:
        i = 0
        # print(f"before adding {val} to list: {self.stream}")
        heapq.heappush(self.stream, val)
        if len(self.stream) > self.localK :
            remove = heapq.heappop(self.stream)
            # print(f"\tRemoved: {remove}")
        # print(f"k-th largest: {self.stream[0]}")
        return self.stream[0]

        
