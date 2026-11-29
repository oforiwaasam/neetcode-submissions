class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if len(intervals) == 1:
            return 0

        # [[1,2],[1,4],[2,4],[4,5]]
        intervals.sort()
        l, count, r = 0, 0, 1

        while r < len(intervals):
            if intervals[r][0] >= intervals[l][1]:
                l = r
            else:
                # overlapping
                if intervals[l][1] > intervals[r][1]:
                    l = r
                count += 1

            r += 1

        return count
            