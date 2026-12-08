class Solution:
    def removeInterval(self, intervals: List[List[int]], toBeRemoved: List[int]) -> List[List[int]]:
        result = []
        s, e = toBeRemoved
        for start, end in intervals:
            if end<=s or start>=e:
                result.append([start, end])
            else:
                if start< s < end:
                    result.append([start, s])
                if start < e < end:
                    result.append([e, end])
        return result
