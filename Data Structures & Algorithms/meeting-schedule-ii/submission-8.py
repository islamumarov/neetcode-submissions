"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, meetings: List[Interval]) -> int:
        meetings.sort(key=lambda x: x.start)

        heap = []
        res = 0

        for m in meetings:
            # add end time to heap 
            while heap and heap[0] <= m.start:
                heapq.heappop(heap)
            heapq.heappush(heap, m.end)
            
            res = max(res, len(heap))
        

        return res