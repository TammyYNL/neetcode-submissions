"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key = lambda interval : interval.start)
        # store end time of the meetings in the room
        # minHeap
        rooms = []
        for interval in intervals:
            if rooms and rooms[0] <= interval.start:
                heapq.heappop(rooms)

            heapq.heappush(rooms, interval.end)

        return len(rooms)
