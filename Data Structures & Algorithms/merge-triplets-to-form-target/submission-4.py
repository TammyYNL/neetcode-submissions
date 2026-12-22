class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x, y, z = target
        a = b = c = 0

        for u, v, w in triplets:
            if u > x or v > y or w > z:
                continue

            a, b, c = max(a, u), max(b, v), max(c, w)

            if (a, b, c) == (x, y, z):
                return True

        return False