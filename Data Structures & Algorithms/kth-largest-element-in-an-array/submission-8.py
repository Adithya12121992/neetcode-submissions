class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        # we will use heap to keep track of the largest elements 

        for elem in nums:
            heapq.heappush(heap, elem)
            if len(heap)>k:
                heapq.heappop(heap)
        return heap[0]