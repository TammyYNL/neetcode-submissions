class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lastOccurance = {}
        left = 0
        right = 0
        n = len(s)
        longest = 0
        while right < n:
            curChar = s[right]
            if curChar in lastOccurance and lastOccurance[curChar] >= left:
                left = lastOccurance[curChar] + 1
            lastOccurance[curChar] = right
            longest = max(longest, right - left + 1)
            right += 1
        return longest