"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # create copy node
        # update random
        # split list
        if not head:
            return None
            
        node = head
        while node:
            next = node.next
            copy = Node(node.val, next)
            node.next = copy
            node = next

        node = head
        while node:
            random = node.random
            copy = node.next
            if random:
                copy.random = random.next
            else:
                copy.random = None
            node = copy.next

        copyHead = head.next
        node = copyHead
        while node.next:
            node.next = node.next.next
            node = node.next

        return copyHead

        