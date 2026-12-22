class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # t -> hashmap: char to freq
        # sliding window
        
        frequencyT = {}

        for char in t:
            frequencyT[char] = frequencyT.get(char, 0) + 1
        
        start = 0
        end = 0
        startChar = s[0]
        satisfied = 0
        if startChar in frequencyT:
            curFrequency = {startChar:1}
            if curFrequency[startChar] == frequencyT[startChar]:
                satisfied += 1
        else:
            curFrequency = {}

        minLen = float("inf")
        minStart = -1
        minEnd = -1

        while start <= end:
            if satisfied == len(frequencyT):
                # update result
                curLen = end-start+1 
                if curLen < minLen:
                    minLen = curLen
                    minStart = start
                    minEnd = end

                # shrink start
                startChar = s[start]
                if startChar in frequencyT:
                    if curFrequency[startChar] == frequencyT[startChar]:
                        satisfied -= 1
                    curFrequency[startChar] -= 1
                start += 1
            else: # not satisfy
                if end == len(s)-1:
                    break
                # expand end
                end += 1
                endChar = s[end]
                if endChar in frequencyT:
                    curFrequency[endChar] = curFrequency.get(endChar, 0) + 1
                    if curFrequency[endChar] == frequencyT[endChar]:
                        satisfied += 1
                
        if minStart != -1:
            return s[minStart:minEnd+1]
        else:
            return ""