#Solution for the Jump game 

"""
# pseduo code:

fun(arr):{
    max_index = 0
    for i in range(len(nums)):{
        if i > max_index:
            return False
    max_index = max(max_index, i + nums[i])
    }
}
"""
#------------------------------------------------

nums =[2, 3, 1, 1, 0, 4]

max_index = 0 # intially
for i in range(len(nums)):
  if i > max_index: # Condtion: current index is greater than the max_index
    print(False) # returns false
  max_index = max(max_index, i+nums[i] ) 
  # updates the max_index by comparing current max & max_index
print(True)

#T.C = O(n)
#S.C = O(1)

#------------------------------------------------

# Leet Code Solution:

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_index = 0
        for i in range(len(nums)):
          if i > max_index:
            return False
          max_index = max(max_index, i+nums[i] )
        return True
        