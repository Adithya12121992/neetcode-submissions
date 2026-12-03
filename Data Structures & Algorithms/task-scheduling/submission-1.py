class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}
        for t in tasks:
            count[t] = count.get(t, 0)+1
        
        heap= [(-c, t) for t,c in count.items()]
        heapq.heapify(heap)
        q = deque()
        i = 0
        while heap or q:
            if not heap:
                i = q[0][0]
            else:
                cnt , task = heapq.heappop(heap)
                i+=1
                if cnt+1 !=0:
                    q.append((i+n, cnt+1, task))
            if q and q[0][0] == i:
                _, cnt, task = q.popleft()
                heapq.heappush(heap, (cnt, task))
        return i