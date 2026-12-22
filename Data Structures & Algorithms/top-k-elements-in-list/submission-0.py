class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for num in nums:
            if num in dic:
                dic[num] += 1
            else:
                dic[num] = 1
        
        maxHeap = []
        for num in dic:
            heapq.heappush(maxHeap, (-dic[num], num))

        result = []
        
        for _ in range(k):
            result.append(heapq.heappop(maxHeap)[1])

        return result