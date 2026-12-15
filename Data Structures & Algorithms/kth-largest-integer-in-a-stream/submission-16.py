import heapq

class KthLargest:
    stream = []
    localK: int

    def __init__(self, k: int, nums: List[int]):
        nums.sort()
        self.stream = nums[-k::]
        heapq.heapify(self.stream)
        self.localK = k
       
    def add(self, val: int) -> int:
        if len(self.stream) >= self.localK:
            heapq.heappushpop(self.stream, val)
        else:
            heapq.heappush(self.stream, val)
      
        return self.stream[0]

        
