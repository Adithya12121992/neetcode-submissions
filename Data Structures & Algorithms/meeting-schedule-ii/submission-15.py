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
        room_id = 0
        intervals.sort(key = lambda x : x.start)
        heap = []
        # iterate through each of the intervals list 
        for each_interval in intervals:
            start = each_interval.start
            end = each_interval.end
            # for each interval list , keep a track of all the meetings that ended , especially their end times , so we push the start and the end time to the heap
            if not heap:
                heapq.heappush(heap, (end, room_id, [(start, end)]))
                room_id+=1
            else:
                prev_end, r_id, prev_interval_list = heap[0]
                if prev_end<=start:
                    prev_end, r_id, popped_item_list = heapq.heappop(heap)
                    prev_end = end
                    popped_item_list.append((start, end))
                    heapq.heappush(heap, (prev_end, r_id, popped_item_list))
                else:
                    heapq.heappush(heap, (end, room_id, [(start, end)]))
                    room_id+=1
        return len(heap)

                

