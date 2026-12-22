class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxLen = 0
        hashset = set()
        # build hashset
        for num in nums:
            hashset.add(num)
        # expand in both directions
        # until hashset is empty
        while hashset:
            curLen = 1
            start = hashset.pop()
            cur = start + 1
            # inc
            while cur in hashset:
                curLen += 1
                hashset.remove(cur)
                cur += 1
            # dec
            cur = start - 1
            while cur in hashset:
                curLen += 1
                hashset.remove(cur)
                cur -= 1
            maxLen = max(maxLen, curLen)

        return maxLen