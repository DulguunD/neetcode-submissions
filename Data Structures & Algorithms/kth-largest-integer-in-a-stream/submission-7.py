class KthLargest:
    stream = []
    localK: int

    def __init__(self, k: int, nums: List[int]):
        # self.stream.extend(nums)
        self.stream = nums[:]
        self.stream.sort()
        # print(f"Inital stream before cutting: {self.stream}")
        self.stream = self.stream[-k::]
        # print(f"** After cutting: {self.stream}")

        self.localK = k
       
    def add(self, val: int) -> int:
        i = 0
        # print(f"before adding {val} to list: {self.stream}")
        
        while i < len(self.stream) and self.stream[i] < val:
            i += 1
        if i > 0 or len(self.stream) < self.localK :
            self.stream.insert(i, val)
            if len(self.stream) > self.localK:
                remove = self.stream.pop(0)
                # print(f"stream: {self.stream}, removed: {remove}")
        # print(f"k-th largest: {self.stream[0]}")
        if self.stream:
            return self.stream[0]

        
