class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[0])
        cnt = 0
        prev_end = intervals[0]
        for start, end in intervals[1:]:
            if start>=prev_end[1]:
                # no overlap
                prev_end = [start, end]
            else:
                cnt+=1
                prev_end[1] = min(prev_end[1], end)
        return (cnt)