class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        i = 0
        amount_of_pops = len(nums) - k
        while i <= amount_of_pops:
            ans = heapq.heappop(nums)
            i += 1

        return ans
