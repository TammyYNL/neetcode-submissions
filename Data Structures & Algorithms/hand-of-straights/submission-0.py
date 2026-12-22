class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # hashmap: number -> frequency
        # minHeap: min number
        if len(hand) % groupSize != 0:
            return False

        frequency = {}
        for card in hand:
            if card in frequency:
                frequency[card] += 1
            else:
                frequency[card] = 1

        minHeap = []
        for card in frequency:
            heapq.heappush(minHeap, card)

        while minHeap:
            curNumber = minHeap[0]
            curGroupSize = 0

            while curGroupSize < groupSize:
                if frequency.get(curNumber, 0) == 0:
                    return False
                frequency[curNumber] -= 1

                if frequency[curNumber] == 0:
                    if minHeap[0] == curNumber:
                        heapq.heappop(minHeap)
                    else:
                        return False
                
                curNumber += 1
                curGroupSize += 1
        
        return True
