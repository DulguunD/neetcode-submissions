import heapq

class KthLargest:
    stream = []
    localK: int

    def __init__(self, k: int, nums: List[int]):
        # heapq.heapify(nums)
        nums.sort()
        self.stream = nums[-k::]
        heapq.heapify(self.stream)
        # print(f"** After cutting: {self.stream}")
        self.localK = k
       
    def add(self, val: int) -> int:
        heapq.heappush(self.stream, val)
        if len(self.stream) > self.localK :
            heapq.heappop(self.stream)
        return self.stream[0]

        
