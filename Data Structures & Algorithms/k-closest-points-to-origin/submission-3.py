class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for p in points:
            x, y = p[0], p[1]
            distance = ((x - 0) ** 2 + (y - 0) ** 2) ** 0.5
            distances.append((distance, x, y))
        
        ans = []

        heapq.heapify(distances)

        while len(ans) < k:
            distance, x, y = heapq.heappop(distances)
            ans.append([x, y])

        return ans
