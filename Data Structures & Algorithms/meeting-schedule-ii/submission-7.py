"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals: return 0
        intervals.sort(key=lambda x: x.start)
        h = [intervals[0].end]

        for i in range(1, len(intervals)):
            cur = intervals[i]
            if cur.start >= h[0]:
                heapq.heappop(h)
            
            heapq.heappush(h, cur.end)
        
        return len(h)