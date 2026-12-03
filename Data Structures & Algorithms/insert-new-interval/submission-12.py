class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        '''intervals.append(newInterval)
        intervals.sort(key = lambda x : x[0])
        res = [intervals[0]]
        for i in range(1, len(intervals)):
            if res[-1][1]>=intervals[i][0]:
                res[-1][1] = max(res[-1][1], intervals[i][1])
            else:
                res.append(intervals[i])
        return res'''
        res = []
        for i in range(len(intervals)):
            # check for the condition where the newInterval is right at the beginning 
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                res.extend(intervals[i:])
                return res
            # the above works if there is no overlap
            elif intervals[i][1] < newInterval[0]:
                res.append(intervals[i])
            # there is an overlap
            else:
                newInterval = [min(intervals[i][0], newInterval[0]), max(intervals[i][1], newInterval[1])]
        res.append(newInterval)
        return res


