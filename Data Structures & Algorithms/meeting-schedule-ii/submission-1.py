"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not len(intervals):
            return 0
        intervals.sort(key = lambda interval : interval.start)
        # store end time of the meetings in the room
        # minHeap
        rooms = [0]
        for interval in intervals:
            if rooms[0] > interval.start:
                heapq.heappush(rooms, interval.end)
            else:
                heapq.heappop(rooms)
                heapq.heappush(rooms, interval.end)

        return len(rooms)
