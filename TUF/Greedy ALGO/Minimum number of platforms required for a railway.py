
# 150. Minimum number of platforms required for a railway

"""
# Pseudo Code:

fun(arr, dept):{
    i=0 ,j=0, count = 0, max_count=0
    arr.sort() , dept.sort()
    while (i<n):{ 
        if (arr[i]<=dept[j]):
            count = count + 1
            i = i +1
        else:
            count = count - 1
            j = j+1
        max_count =max(max_count, count)
        }
    return max_count
}
"""
#--------------------------------------------------

# Leetcode Solution
class Solution:
    def findPlatform(self, Arrival, Departure):
        #your code goes here
        Arrival.sort()
        Departure.sort()
        n = len(Arrival)
        i=0, j =0
        count = 0
        max_count = 0
        while i<n:
            if Arrival[i] <= Departure[j]:
                count +=1
                i= i+1
            else:
                count -=1
                j+=1
            max_count=max(max_count, count)
        return max_count

