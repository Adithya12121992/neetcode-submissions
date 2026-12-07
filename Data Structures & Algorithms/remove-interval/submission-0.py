class Solution:
    def removeInterval(self, intervals: List[List[int]], toBeRemoved: List[int]) -> List[List[int]]:
        result = []
        for curr_start, curr_end in intervals:
            if curr_end <= toBeRemoved[0] or curr_start >=toBeRemoved[1]:
                result.append([curr_start, curr_end])
            else:
                if curr_start < toBeRemoved[0]:
                    result.append([curr_start, toBeRemoved[0]])
                if curr_end> toBeRemoved[1]:
                    result.append([toBeRemoved[1], curr_end])
        return result
        