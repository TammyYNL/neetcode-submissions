class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        count = len(gas)
        extra_gas = [gas[i]-cost[i] for i in range(count)]

        accumulated_gas = 0
        visited = 0

        for i in range(count*2):
            index = i % count
            accumulated_gas += extra_gas[index]
            visited += 1

            if accumulated_gas < 0:
                accumulated_gas = 0
                visited = 0
                continue

            if visited == count:
                return i - count + 1

        return -1