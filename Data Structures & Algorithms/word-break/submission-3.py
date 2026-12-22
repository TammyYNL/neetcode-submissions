class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # build trie
        trie = Trie(s)
        for word in wordDict:
            trie.insert(word)
        # wordBreakHelper result index -> boolean
        memo = {}

        def wordBreakHelper(startIndex):
            if startIndex == len(s):
                memo[startIndex] = True
                return True
            # multiple wordBreak options, recursion
            for endIndex in trie.searchStartWord(startIndex):
                if endIndex + 1 in memo:
                    if memo[endIndex + 1]:
                        memo[startIndex] = True
                        return True
                    else:
                        continue
                
                if wordBreakHelper(endIndex + 1):
                    memo[startIndex] = True
                    return True
                    
            memo[startIndex] = False
            return False
        
        return wordBreakHelper(0)

class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class Trie:
    def __init__(self, s):
        self.root = TrieNode()
        self.s = s

    def insert(self, word):
        curNode = self.root
        for char in word:
            if char not in curNode.children:
                curNode.children[char] = TrieNode()
            curNode = curNode.children[char]
        curNode.word = True
    
    def searchStartWord(self, startIndex):
        # possible end index of the word
        result = []
        curNode = self.root
        for i in range(startIndex, len(self.s)):
            if self.s[i] not in curNode.children:
                return result
            curNode = curNode.children[self.s[i]]
            if curNode.word:
                result.append(i)
        return result







