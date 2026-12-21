class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        dict1 = {}
        for elem in tasks:
            dict1[elem] = 1+dict1.get(elem, 0)
        queue = deque()
        heap = [(-val, key) for key, val in dict1.items()]
        heapq.heapify(heap)
        i = 0
        while heap or queue:
            # max elem will be in the top of the heap
            i+=1
            if not heap:
                i = queue[0][0]
            else:
                cnt, task = heapq.heappop(heap)
                if cnt+1 != 0:
                    queue.append((i+n, cnt+1, task))
                
            if queue and queue[0][0]<=i:
                _, cnt1, task = queue.popleft()
                heapq.heappush(heap, (cnt1, task))
        return i
            