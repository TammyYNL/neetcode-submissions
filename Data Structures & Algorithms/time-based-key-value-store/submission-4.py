from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        history = self.store.get(key, [])

        if not history or timestamp < history[0][0]:
            return ""

        left, right = 0, len(history) - 1

        while left < right:
            mid = (left + right + 1) // 2

            if history[mid][0] <= timestamp:
                left = mid
            else:
                right = mid - 1

        return history[left][1]