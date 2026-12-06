class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        adj_list = defaultdict(int)
        for task in tasks:
            adj_list[task]+=1
        # X:2, Y:2

        # it only makes sense for us to start from the task which has the max count of tasks

        cnt = 0
        # push all the tasks to the heap
        heap = [(-y, x) for x,y in adj_list.items()]
        heapq.heapify(heap)
        # so create a loop , where you pop the min element ie: maximum task cnt ( use min heap logic), once you process it add +1 to that task and we have to wait for n seconds for cool down period, so for cool down , push it to a queue
        queue =deque()
        i = 0
        while heap or queue:
            if not heap:
                i = queue[0][0]
            else:
                i+=1
                rem_cnt, task = heapq.heappop(heap)
                if rem_cnt+1 != 0:
                    queue.append((i+n, rem_cnt+1, task))
            if queue and queue[0][0] == i:
                _, cnt1, task = queue.popleft()
                heapq.heappush(heap, (cnt1, task))
            
        return i