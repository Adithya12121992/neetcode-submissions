class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1 = defaultdict(int)
        for num in nums:
            dict1[num]+=1
        heap = []
        for key, val in dict1.items():
            heapq.heappush(heap, (val, key))
            if len(heap)>k:
                heapq.heappop(heap)
        return [x[1] for x in heap]