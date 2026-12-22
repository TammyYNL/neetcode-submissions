# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, None)

        # head -> tail, reverse arrow
        prevNode = dummy
        node = head
        while node:
            nextNode = node.next
            node.next = prevNode
            prevNode = node
            node = nextNode

        # tail -> head, reverse arrow
        # remove nth
        index = 1
        node = prevNode
        prevNode = None
        while node:
            if index == n:
                node = node.next
                index += 1
                continue
            nextNode = node.next
            node.next = prevNode
            prevNode = node
            node = nextNode
            index += 1

        # return
        return dummy.next