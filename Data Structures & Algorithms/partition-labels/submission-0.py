class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        result = []
        # consturct char -> last occurrence index
        lastOccurenceIndex = {}
        for index, char in enumerate(s):
            lastOccurenceIndex[char] = index
        # two pointer to find partition
        start = 0
        end = 0
        lastStart = 0
        while start < len(s):
            while start <= end:
                startChar = s[start]
                end = max(end, lastOccurenceIndex[startChar])
                start += 1
            result.append(start-lastStart)
            end = start
            lastStart = start
        return result