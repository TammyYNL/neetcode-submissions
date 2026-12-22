# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None:
            return None
            
        curNode = head
        nextNode = curNode.next
        curNode.next = None
        while nextNode != None:
            nextNext = nextNode.next
            nextNode.next = curNode
            curNode = nextNode
            nextNode = nextNext
        return curNode
