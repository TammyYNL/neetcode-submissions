class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        dp = [False]*n
        longest = 1
        longestStart = 0

        for start in range(n-1, -1, -1):
            for end in range(n-1, start-1, -1):
                if start == end:
                    dp[end] = True
                    continue

                if start == end-1:
                    if s[start] == s[end]:
                        dp[end] = True
                        if longest < end-start+1:
                            longest = end-start+1
                            longestStart = start
                    else:
                        dp[end] = False
                    continue
                    
                if dp[end-1] and s[start] == s[end]:
                        dp[end] = True
                        if longest < end-start+1:
                            longest = end-start+1
                            longestStart = start
                else:
                    dp[end] = False

        return s[longestStart:longestStart+longest]