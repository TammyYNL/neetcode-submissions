class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for s in strs:
            frequencyMap = [0]*26
            for char in s:
                frequencyMap[ord(char) - ord('a')] += 1
            key = tuple(frequencyMap)
            if key in hashmap:
                hashmap[key].append(s)
            else:
                hashmap[key] = [s]
        return list(hashmap.values())