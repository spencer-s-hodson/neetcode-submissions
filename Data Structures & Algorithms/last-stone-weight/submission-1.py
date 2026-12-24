class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]

        heapq.heapify(stones)

        while stones:
            if len(stones) == 1:
                return -stones[0]

            y = heapq.heappop(stones)
            x = heapq.heappop(stones)

            new_stone = y - x

            if new_stone != 0:
                heapq.heappush(stones, new_stone)


        return 0