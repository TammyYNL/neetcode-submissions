class Solution:
    def isHappy(self, n: int) -> bool:
        curNum = n
        seen = set()
        seen.add(curNum)
        
        while True:
            if curNum == 1:
                return True
            curNum = sum(int(digit) ** 2 for digit in str(curNum))
            if curNum in seen:
                return False
            seen.add(curNum)
        
        return True