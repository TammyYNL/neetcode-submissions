# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 == None:
            return list2
        
        if list2 == None:
            return list1

        if list1.val <= list2.val:
            head = list1
            other = list2
        else:
            head = list2
            other = list1
        
        cur = head

        while other != None:
            while cur.next != None and cur.next.val <= other.val:
                cur = cur.next

            curNext = cur.next # store copy
            cur.next = other # link
            cur = other # advance cur
            other = curNext # swap other

        return head