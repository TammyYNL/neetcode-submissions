class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        result = []
        # consturct char -> last occurrence index
        lastOccurenceIndex = {}
        for index, char in enumerate(s):
            lastOccurenceIndex[char] = index
        # two pointers to find partition
        start = 0
        end = 0
        for index, char in enumerate(s):
            end = max(end, lastOccurenceIndex[s[index]])

            if index == end:
                result.append(end-start+1)
                start = end + 1
        
        return result