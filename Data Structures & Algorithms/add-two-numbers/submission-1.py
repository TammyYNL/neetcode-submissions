# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        curL1 = l1
        curL2 = l2
    
        dummyHead = ListNode(0, None)
        curHead = dummyHead

        carry = 0
        
        while curL1 or curL2:

            l1Val = 0
            l2Val = 0

            if curL1:
                l1Val = curL1.val
                curL1 = curL1.next

            if curL2:
                l2Val = curL2.val
                curL2 = curL2.next

            curResult = l1Val+l2Val+carry

            if curResult >= 10:
                carry = 1
            else:
                carry = 0

            curNode = ListNode(curResult % 10, None)
            curHead.next = curNode
            curHead = curNode

        if carry:
            curHead.next = ListNode(1, None)

        return dummyHead.next
            