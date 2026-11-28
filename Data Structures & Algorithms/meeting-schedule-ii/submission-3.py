"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)
        min_heap = []
        res = 0
        for i in range(len(intervals)):
            if not min_heap or min_heap[0] > intervals[i].start:
                heapq.heappush(min_heap, intervals[i].end)
                res +=1
            else:
                heapq.heappop(min_heap)
                heapq.heappush(min_heap, intervals[i].end)
        
        return res
