class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        dict1  = {}
        for task in tasks:
            dict1[task] = dict1.get(task, 0)+1
        
        heap = [(-y, x) for x, y in dict1.items()]
        heapq.heapify(heap)
        queue = deque()

        # the way to solve this problem would be , first lets pop the heap , we will be starting with the task which has maximum count
        # we have a queue to store the task which has been complered and is in cooldown period
        i = 0
        while heap or queue:
            i+=1
            if not heap:
                i = queue[0][0]
            else:
                cnt, task = heapq.heappop(heap)
                if cnt+1!=0:
                    queue.append((i+n, cnt+1, task))
            
            if queue and queue[0][0]<=i:
                _, cnt1, task = queue.popleft()
                heapq.heappush(heap, (cnt1, task))
        return i
                
                
