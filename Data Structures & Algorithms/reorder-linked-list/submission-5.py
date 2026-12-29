# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        def reverse_nodes(node):
            prev = None
            while node:
                temp = node.next
                node.next = prev
                prev = node
                node = temp
            return prev
        slow = head
        fast = head.next
        while slow and fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        reversed_list = reverse_nodes(slow.next)
        slow.next = None
        curr = head
        curr1 = reversed_list
        mainHead = ListNode()
        node = mainHead
        flag = True
        while curr and curr1:
            if flag:
                next_node = curr.next
                node.next = curr
                curr = next_node
            else:
                next_node1 = curr1.next
                node.next = curr1
                curr1 = next_node1
            node = node.next
            flag = not flag
        node.next = curr if curr else curr1

        