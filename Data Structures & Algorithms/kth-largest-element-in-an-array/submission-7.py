class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        self.heap = []
        self.capacity = k
        for elem in nums:
            heapq.heappush(self.heap, elem)
            if len(self.heap)>self.capacity:
                heapq.heappop(self.heap)
        return self.heap[0]