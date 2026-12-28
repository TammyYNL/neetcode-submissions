class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        water = 0
        occupied = 0
        # find max height
        maxHeight = height[0]
        maxIndex = 0
        for i, h in enumerate(height):
            if h >= maxHeight:
                maxHeight = h
                maxIndex = i
        # left to right, asc
        l = 0
        for r in range(1, maxIndex+1):
            if height[r] >= height[l]:
                if r > l+1:
                    water += (r-l-1)*height[l]
                    water -= occupied
                    occupied = 0
                l = r
            else:
                occupied += height[r]
        # right to left, desc
        r = n-1
        for l in range(n-2, maxIndex-1, -1):
            if height[l] >= height[r]:
                if l < r-1:
                    water += (r-l-1)*height[r]
                    water -= occupied
                    occupied = 0
                r = l
            else:
                occupied += height[l]
        return water
