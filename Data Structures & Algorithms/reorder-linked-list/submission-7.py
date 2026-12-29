# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        def reverse_list(root):
            prev = None
            while root:
                temp = root.next
                root.next = prev
                prev = root
                root = temp
            return prev
        slow = head
        fast = head.next
        while slow and fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        reversed_list = reverse_list(slow.next)
        slow.next = None
        curr = head
        curr1 = reversed_list
        flag = True
        mainHead = ListNode()
        node = mainHead
        while curr1:
            if flag:
                temp = curr.next
                node.next = curr
                curr = temp
            else:
                temp1 = curr1.next
                node.next = curr1
                curr1 = temp1
            node = node.next
            flag = not flag
        node.next = curr if curr else curr1

        