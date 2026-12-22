class Solution:
    def checkValidString(self, s: str) -> bool:
        needOpenCount = {0}

        for i in range(len(s)-1, -1, -1):
            newNeedOpenCount = set()
            if s[i] == '(':
                for count in needOpenCount:
                    if count >= 1:
                        newNeedOpenCount.add(count - 1)
            elif s[i] == ')':
                for count in needOpenCount:
                    newNeedOpenCount.add(count +1)
            else:
                for count in needOpenCount:
                    newNeedOpenCount.add(count)
                    newNeedOpenCount.add(count +1)
                    if count >= 1:
                        newNeedOpenCount.add(count - 1)
            needOpenCount = newNeedOpenCount

        return 0 in needOpenCount