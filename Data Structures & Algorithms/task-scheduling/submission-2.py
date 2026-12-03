class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        dict1 = {}
        for task in tasks:
            dict1[task]= dict1.get(task, 0)+1
        heap = [ (-val, key) for key, val in dict1.items()]
        heapq.heapify(heap)
        queue = deque()
        i=0
        while heap or queue:
            if not heap:
                i = queue[0][0]
            else:
                cnt, task = heapq.heappop(heap)
                i+=1
                if cnt+1 != 0:
                    queue.append((i+n, cnt+1, task))
            if queue and queue[0][0] == i:
                _, cnt1, task = queue.popleft()
                heapq.heappush(heap, (cnt1, task))
        return i
            
