"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        intervals.sort(key = lambda x:x.start)
        merged = []

        for interval in intervals:
            if merged and merged[0] <= interval.start:
                heapq.heappop(merged)
            heapq.heappush(merged, interval.end)
        
        return len(merged)