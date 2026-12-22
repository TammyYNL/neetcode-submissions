class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def calHours(k):
            hours = 0
            for pile in piles:
                hours += math.ceil(pile / k) 
            return hours

        left = 1
        right = max(piles)

        while left < right:
            middle = (left + right) // 2
            if calHours(middle) <= h:
                right = middle
            else:
                left = middle + 1
        return right