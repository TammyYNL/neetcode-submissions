class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        len1 = len(s1)
        len2 = len(s2)
        len3 = len(s3)

        memo = {}


        def interleaveHelper(index1, index2):
            if (index1, index2) in memo:
                return memo[(index1, index2)]

            if index1 >= len1:
                return s2[index2:] == s3[index1+index2:]
            if index2 >= len2:
                return s1[index1:] == s3[index1+index2:]

            if s1[index1] == s3[index1+index2]:
                if interleaveHelper(index1+1, index2):
                    memo[(index1, index2)] = True
                    return True
            if s2[index2] == s3[index1+index2]:
                if interleaveHelper(index1, index2+1):
                    memo[(index1, index2)] = True
                    return True
                memo[(index1, index2)] = False
            return False

        
        if len1 + len2 != len3:
            return False

        return interleaveHelper(0, 0)