# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find middle node
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next
            fast = fast.next
        
        # cut
        cur = slow.next
        slow.next = None
        prev = None

        # reverse the 2nd half
        while cur:
            next = cur.next
            cur.next = prev
            prev = cur
            cur = next
        
        tail = prev

        # interleave and advance
        while tail:
            headNext = head.next
            head.next = tail
            tailNext = tail.next
            tail.next = headNext
            head = headNext
            tail = tailNext
            