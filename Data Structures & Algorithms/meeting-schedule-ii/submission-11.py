"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # this problem can be solved using the heap silution
        # 1. start by sorting the times
        # 2. initially if the heap is empty , start by inserting only the end time to heap
        # 3. if the smallest element in the heap is lesser than the current elem ? yes --> heappop and heappush the new end_time
        # if no , insert a new end time 
        # return len(heap)

        heap = []
        intervals.sort(key = lambda x: x.start)
        for each_interval in intervals:
            start = each_interval.start
            end = each_interval.end
            if not heap:
                heapq.heappush(heap, end)
                continue
            else:
                if heap[0] > start:
                    heapq.heappush(heap, end)
                else:
                    heapq.heappop(heap)
                    heapq.heappush(heap, end)
        return len(heap)
