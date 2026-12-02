# Solution for 209. Jump Game II
"""
# pseduo code:

fun(arr):{
    i=0, r =0, jumps=0 
    n = len(jumps)
    while(r< n-1):{
        furthest = 0
        for(i= l --> r){
            furthest = max(furthest, i+nums[i])
        l=r+1
        r= furthest
        jumps += 1
        }
    return jumps
    }
}
"""
#-----------------------------------

#T.C = O(n)
#S.C = O(1)

nums = [5, 9, 3, 2, 1, 0, 2, 3, 3, 1, 0, 0]
n = len(nums)
jumps = 0
l = 0
r = 0
while r < n - 1: # condition to enter while loop
    # Find the farthest index we can reach
    # from all positions in the current range [l, r]
    furthest = 0
    for i in range(l, r + 1):
        furthest = max(furthest, i + nums[i]) # updates furthest index reachable value
    # Move to the next range
    l = r + 1
    r = furthest # furthest reachable index point
    jumps += 1 # updates jump count +1 for every range
print(jumps)

#-----------------------------------

# Leet Code Solution:

class Solution:
    def jump(self, nums):
        jumps=0
        l=0
        r=0
        while(r < n-1):
            furthest = 0
            for i in range(l,r+1):
                furthest = max(furthest, i+nums[i])
            l=r+1
            r = furthest
            jumps +=1
        return jumps

