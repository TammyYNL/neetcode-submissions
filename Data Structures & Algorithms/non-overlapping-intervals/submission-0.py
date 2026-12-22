class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # sort
        # loop
        # detect overalp
        # remove

        intervals.sort(key = lambda interval : interval[0])
        prev = None
        count = 0
        
        for interval in intervals:
            if not prev or prev[1] <= interval[0]:
                prev = interval
                continue
            
            count += 1
            if prev[1] > interval[1]:
                prev = interval
                

        return count