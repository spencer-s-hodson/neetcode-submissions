class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        ans = []
        i = 0

        while i < len(intervals):
            curr = intervals[i]
            # newInterval end before curr interval starts
            if newInterval[1] < curr[0]:
                ans.append(newInterval)
                return ans + intervals[i:]

            # curr interval ends before newInterval starts
            elif newInterval[0] > curr[1]:
                ans.append(intervals[i])
                
            # curr interval and newInterval overlap
            else:
                newInterval = [
                    min(newInterval[0], curr[0]),
                    max(newInterval[1], curr[1])
                ]

            i += 1

        ans.append(newInterval)
        return ans
