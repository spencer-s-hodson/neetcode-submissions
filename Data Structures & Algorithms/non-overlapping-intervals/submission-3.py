class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        count = 0
        prev_end = float("-inf")

        intervals.sort(key=lambda x: x[0])

        for start, end in intervals:
            if start < prev_end:
                count += 1
                prev_end = min(prev_end, end)

            else:
                prev_end = end

        return count