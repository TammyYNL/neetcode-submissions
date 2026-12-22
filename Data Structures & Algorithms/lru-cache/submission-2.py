class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = Node(None, None, 0, 0)
        self.tail = Node(None, None, 0, 0)
        self.head.nextNode = self.tail
        self.tail.prevNode = self.head
        self.cache = {}

    def removeNode(self, node):
        prevNode = node.prevNode
        nextNode = node.nextNode
        prevNode.nextNode = nextNode
        nextNode.prevNode = prevNode
        
    def addToTail(self, node):
        lastNode = self.tail.prevNode
        lastNode.nextNode = node
        node.prevNode = lastNode
        node.nextNode = self.tail
        self.tail.prevNode = node

    def get(self, key: int) -> int:
        node = self.cache.get(key, None)
        if node:
            self.removeNode(node)
            self.addToTail(node)
            return node.val
        else:
            return -1
        
    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.removeNode(node)
            self.addToTail(node)
        else:
            node = Node(None, None, key, value)
            self.addToTail(node)
            self.cache[key] = node
        
        if len(self.cache) > self.capacity:
            firstNode = self.head.nextNode
            self.removeNode(firstNode)
            del self.cache[firstNode.key]
        
class Node:
    def __init__(self, prevNode: Node, nextNode: Node, key:int, val: int): 
        self.prevNode = prevNode
        self.nextNode = nextNode
        self.key = key
        self.val = val
    