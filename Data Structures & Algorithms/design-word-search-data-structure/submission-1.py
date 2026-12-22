class WordDictionary:

    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        cur = self.root
        for w in word:
            if w not in cur.children:
                cur.children[w] = Node()
            cur = cur.children[w]
        cur.eow = True

    def search(self, word: str) -> bool:

        def searchFrom(node, wordIndex) -> bool:
            if node == None:
                return False

            if wordIndex == len(word):
                return node.eow

            curChar = word[wordIndex]
            if curChar == '.':
                for nextNode in node.children.values():
                    if searchFrom(nextNode, wordIndex+1):
                        return True
                return False
            
            return searchFrom(node.children.get(curChar), wordIndex+1)

        return searchFrom(self.root, 0)

class Node:

    def __init__(self):
        self.children = {}
        self.eow = False