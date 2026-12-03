class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[0])
        cnt = 0
        prev_end = intervals[0][1]
        for start, end in intervals[1:]:
            if start>=prev_end:
                # no overlap
                prev_end = end
            else:
                cnt+=1
                prev_end = min(prev_end, end)
        return (cnt)