class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.nums = nums
        self.k = k

        heapq.heapify(self.nums)
        self.helper()
        
        print(self.nums)
        

    def add(self, val: int) -> int:
        heapq.heappush(self.nums, val)

        self.helper()

        return self.nums[0]

    def helper(self):
        while len(self.nums) > self.k:
            heapq.heappop(self.nums)

