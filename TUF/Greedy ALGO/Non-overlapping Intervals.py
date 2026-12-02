# solution for: 89. Non-overlapping Intervals

class Solution:
    def MaximumNonOverlappingIntervals(self, Intervals):
        #your code goes here
        Intervals.sort(key=lambda x: x[1])
        last_end = Intervals[0][1]
        removed = 0
        for i in range(1, len(Intervals)):
            start, end = Intervals[i]
            if start >= last_end:
                last_end = end
            else:
                removed += 1
        return removed

# Time complexity : O(N log N) - sorting
# Space complexity : O(1) auxiliary space apart from the sorting implementation


#-------------------------------------------------------

intervals = [[1, 2], [1, 2], [1, 2]]

intervals.sort(key=lambda x: x[1])
last_end = intervals[0][1]
removed = 0
for i in range(1, len(intervals)):
    start, end = intervals[i]
    if start >= last_end:
        last_end = end
    else:
        removed += 1

print("Minimum intervals to remove:", removed)

#-------------------------------------------------------

"""
# pseduo code:
fun(intervals):{
    intervals.sort(key = ending time)
    last_end = intervals[0][1]
    removed = 0
    for i in range(1, len(intervals)):{
        start = intervals[i][0]
        end = intervals[i][1]
        if start >= last_end:{
            last_end = end
        }
        else:{
            removed = removed + 1
        }
    }
    print(removed)
}
"""

# APPROCH:

"""
START
Create a list of intervals
Sort intervals based on their ending time
Set last_end = end time of first interval
Set removed = 0
FOR each interval starting from the second interval:
    Get start and end of current interval
    IF start >= last_end:
        Update last_end = end
    ELSE:
        Increase removed by 1
PRINT removed
END

"""



