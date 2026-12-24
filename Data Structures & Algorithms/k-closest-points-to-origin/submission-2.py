class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        points.sort(key=lambda p: p[0]**2 + p[1]**2)
        return points[:k]









        # distances = []
        # for i, p in enumerate(points):
        #     x, y = p[0], p[1]
        #     distance = ((x - 0) ** 2 + (y - 0) ** 2) ** 0.5
        #     distances.append((distance, i))
        
        # ans = []

        # heapq.heapify(distances)

        # while len(ans) < k:
        #     index = heapq.heappop(distances)[1]
        #     ans.append(points[index])

        # return ans
