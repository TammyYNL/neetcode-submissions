class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort 
        intervals.sort(key = lambda interval : interval[0])

        result = []

        # merge
        curInterval = intervals[0]

        for i in range(1, len(intervals)):
            # start new
            if curInterval[1] < intervals[i][0]:
                result.append(curInterval)
                curInterval = intervals[i]
            # merge
            else:
                curInterval[1] = max(curInterval[1], intervals[i][1])
            
        result.append(curInterval)

        return result

        