"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        
        itvs = sorted(intervals, key=lambda itv:itv.start)
        prev = itvs[0]
        for i in range(1, len(itvs)):
            if itvs[i].start < prev.end:
                return False
            prev = itvs[i]
        return True
            
