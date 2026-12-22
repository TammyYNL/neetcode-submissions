class PrefixTree:

    def __init__(self):
        self.root = PrefixTreeNode()
        
    def insert(self, word: str) -> None:
        cur = self.root
        for w in word:
            if w not in cur.children:
                cur.children[w] = PrefixTreeNode()
            cur = cur.children[w]
        cur.eow = True

    def search(self, word: str) -> bool:
        cur = self.root
        for w in word:
            if w not in cur.children:
                return False
            cur = cur.children[w]
        return cur.eow

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for p in prefix:
            if p not in cur.children:
                return False
            cur = cur.children[p]
        return True
        
class PrefixTreeNode:
    def __init__(self):
        self.children = {}
        self.eow = False # end of a world