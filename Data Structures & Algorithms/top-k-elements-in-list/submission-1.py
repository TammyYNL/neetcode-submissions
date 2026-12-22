class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for num in nums:
            if num in dic:
                dic[num] += 1
            else:
                dic[num] = 1
        
        minHeap = []
        for num in dic:
            heapq.heappush(minHeap, (dic[num], num))
            if len(minHeap) > k:
                heapq.heappop(minHeap)

        result = []
        
        for _ in range(k):
            result.append(heapq.heappop(minHeap)[1])

        return result