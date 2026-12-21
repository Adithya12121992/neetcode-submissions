# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        mainHead = ListNode(0)
        curr = mainHead
        while l1 or l2 or carry!=0:
            val1, val2 = 0,0
            if l1:
                val1 = l1.val
            if l2:
                val2 = l2.val

            carry, rem = divmod(carry+val1+val2, 10)
            curr.next = ListNode(rem)
            curr = curr.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        
        return mainHead.next
