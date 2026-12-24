class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        ans = []
        i = 0

        while i < len(intervals):
            # new interval ends before interval starts
            if newInterval[1] < intervals[i][0]:
                ans.append(newInterval)
                return ans + intervals[i:]

            elif newInterval[0] > intervals[i][1]:
                ans.append(intervals[i])

            # need to merge
            else:
                newInterval = [
                    min(newInterval[0], intervals[i][0]),
                    max(newInterval[1], intervals[i][1])
                ]

            i += 1

        ans.append(newInterval)
        return ans
