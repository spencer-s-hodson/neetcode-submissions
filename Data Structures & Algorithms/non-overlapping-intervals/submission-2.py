class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        count = 0

        prev = 0
        curr = 1

        intervals.sort(key=lambda x: x[0])

        while curr < len(intervals):
            # if the 2 intervals overlap
            if intervals[curr][0] < intervals[prev][1]:                
                # prev meeting ends later
                if intervals[prev][1] > intervals[curr][1]:
                    prev = curr

                count += 1

            # if the intervals don't overlap
            else:
                prev = curr
            
            curr += 1

        return count
        