class Solution:
    def numDecodings(self, s: str) -> int:
        sLen = len(s)
        dp = [0]*(sLen+1)
        dp[sLen] = 1

        def validTwoDigitLetter(s):
            sInt = int(s)
            if sInt <= 26 and sInt >= 10:
                return True
            return False

        for i in range(sLen-1, -1, -1):
            if s[i] != "0":
                dp[i] = dp[i+1]
            if validTwoDigitLetter(s[i:i+2]):
                dp[i] += dp[i+2]
        
        return dp[0]