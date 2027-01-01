class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for s in strs:
            sLen = len(s)
            sLenStr = f"{sLen:03d}"
            result.append(sLenStr)
            result.append(s)
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result = []
        index = 0
        while index < len(s):
            strLen = int(s[index:index+3])
            result.append(s[index+3:index+3+strLen])
            index = index+3+strLen
        return result