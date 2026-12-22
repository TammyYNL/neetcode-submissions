class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def helper(numOpen, numPair, curStr):
            if numPair == n:
                result.append(curStr)
                return
            if numOpen == numPair:
                helper(numOpen+1, numPair, curStr+"(")
            elif numOpen == n:
                helper(numOpen, numPair+1, curStr+")")
            else:
                helper(numOpen+1, numPair, curStr+"(")
                helper(numOpen, numPair+1, curStr+")")

        helper(0, 0, "")
        return result