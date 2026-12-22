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
            if wordIndex == len(word):
                return node.eow

            curChar = word[wordIndex]
            if curChar == '.':
                for char in node.children:
                    if searchFrom(node.children[char], wordIndex+1):
                        return True
                return False
            
            if curChar in node.children:
                return searchFrom(node.children[curChar], wordIndex+1)
            else:
                return False

        return searchFrom(self.root, 0)

class Node:

    def __init__(self):
        self.children = {}
        self.eow = False