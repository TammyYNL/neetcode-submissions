from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)

        if m > n:
            return False

        remaining = Counter(s1)
        missing = m

        for right in range(n):
            # Add incoming character
            incoming = s2[right]

            if remaining[incoming] > 0:
                missing -= 1

            remaining[incoming] -= 1

            # Remove outgoing character
            if right >= m:
                outgoing = s2[right - m]

                remaining[outgoing] += 1

                if remaining[outgoing] > 0:
                    missing += 1

            if missing == 0:
                return True

        return False