class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []
        newStart, newEnd = newInterval
        inserted = False
        for start, end in intervals:
            # before
            if end < newStart:
                result.append([start,end])
                continue

            # after
            if start > newEnd:
                if not inserted:
                    result.append([newStart, newEnd])
                    inserted = True

                result.append([start,end])
                continue

            # merge
            newStart = min(start,newStart)
            newEnd = max(end,newEnd)

        if not inserted:
            result.append([newStart, newEnd])

        return result