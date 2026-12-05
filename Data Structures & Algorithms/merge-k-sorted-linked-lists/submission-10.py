# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []

        for i, curr in enumerate(lists):
            if curr:
                heapq.heappush(heap, (curr.val, i, curr))
        
        mainNode = ListNode(0)
        curr = mainNode
        while len(heap)>0:
            # pop from the heap for the first small elem
            val, index, node = heapq.heappop(heap)
            curr.next = ListNode(val, None)
            node = node.next
            curr = curr.next
            if node:
                heapq.heappush(heap, (node.val, index, node))
        return mainNode.next