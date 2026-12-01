"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # first sort the meeting rooms by their start times 

        intervals.sort(key = lambda x : x.start)
        heap = []
        # iterate through each of the intervals list 
        for each_interval in intervals:
            start = each_interval.start
            end = each_interval.end
            # for each interval list , keep a track of all the meetings that ended , especially their end times , so we push the start and the end time to the heap
            if not heap:
                heapq.heappush(heap, end)
            else:
                if start>=heap[0]:
                    heapq.heappop(heap)
                    heapq.heappush(heap, end)
                else:
                    heapq.heappush(heap, end)
        return len(heap)

                

