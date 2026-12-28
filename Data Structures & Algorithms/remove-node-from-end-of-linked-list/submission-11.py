# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        curr = head
        while curr:
            curr = curr.next
            size+=1
        idx_to_remove = size-n
        mainHead = head
        curr = mainHead
        i = 0
        if idx_to_remove == 0:
            return curr.next
        while i<idx_to_remove-1:
            curr = curr.next
            i+=1
        if curr.next and curr.next.next:
            curr.next = curr.next.next
        else:
            curr.next = None
        return mainHead