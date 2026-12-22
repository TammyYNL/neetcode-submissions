# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummyHead = ListNode(0)
        curHead = dummyHead

        carry = 0
        
        while l1 or l2 or carry:

            l1Val = 0
            l2Val = 0

            if l1:
                l1Val = l1.val
                l1 = l1.next

            if l2:
                l2Val = l2.val
                l2 = l2.next

            curResult = l1Val+l2Val+carry
            carry = curResult // 10
            
            curNode = ListNode(curResult % 10)
            curHead.next = curNode
            curHead = curNode

        return dummyHead.next
            