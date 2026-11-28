"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda x: x.start)
        prev_end = None
        for each_interval in intervals:
            start = each_interval.start
            end = each_interval.end
            if prev_end:
                if prev_end>start:
                    return False
            prev_end = end
        return True