class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # hashmap: number -> frequency
        # minHeap: min number
        if len(hand) % groupSize != 0:
            return False

        frequency = {}
        for card in hand:
            frequency[card] = frequency.get(card, 0) + 1

        minHeap = list(frequency)
        heapq.heapify(minHeap)

        while minHeap:
            start = minHeap[0]

            for num in range(start, start + groupSize):
                if frequency.get(num, 0) == 0:
                    return False
                frequency[num] -= 1

                if frequency[num] == 0:
                    if minHeap[0] == num:
                        heapq.heappop(minHeap)
                    else:
                        return False
        
        return True
