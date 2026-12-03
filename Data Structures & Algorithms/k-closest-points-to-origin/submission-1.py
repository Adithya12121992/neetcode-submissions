class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for x, y in points:
            dist = round(math.sqrt((x**2)+(y**2)),5)
            heapq.heappush(heap, [dist, x, y])
        res = []
        i = 0
        while i<k:
            dist, x1, y1 = heapq.heappop(heap)
            res.append([x1, y1])
            i+=1
        return res