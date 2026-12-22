class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # maxHeap: (temperature, step)
        prev = []
        days = len(temperatures)
        results = [0]*days

        for i in range(days-2, -1, -1):
            cur = []

            minStep = float("inf")

            while prev:
                neg_temperature, step = heapq.heappop(prev)
                temperature = -neg_temperature
                if temperatures[i] < temperature:
                    heapq.heappush(cur, (-temperature, step+1))
                    if step+1 < minStep:
                        minStep = step+1
                        results[i] = minStep

            if temperatures[i] < temperatures[i+1]:
                heapq.heappush(cur, (-temperatures[i+1], 1))
                results[i] = 1

            prev = cur

        return results