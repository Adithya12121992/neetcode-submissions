# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        mainNode = ListNode(0, head)
        leftprev, curr = mainNode, head
        for _ in range(left-1):
            leftprev = curr
            curr = curr.next
        prev = None
        for _ in range(left, right+1):
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        leftprev.next.next = curr
        leftprev.next = prev
        return mainNode.next