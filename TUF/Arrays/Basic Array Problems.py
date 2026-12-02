# 2011 final value of variable after performing operations
# time complexity = O(n)
operations = ["--X","X++","X++","X++","X++"]
ans = 0
for i in operations:
    if i=="--X" or i =="X--":
        ans-=1
    else:
        ans +=1
print(ans)

#----------------------------------------------------

#771. Jewels and Stones
#Time complexity = O(n²)
stones = [56,32,32,32,23,12,21,43,34,56,65]
jewels = [32]
ans=0
for i in jewels:
    for j in stones:
        if i==j:
            ans+=1
print(ans)
 
#Time complexity = O(n²)   
# does not count duplicate jewels 
stones = "aAAbbbb"
jewels = "aA"
count = 0
for i in jewels:
    if i in stones:
        count += 1
print(count)

#Time complexity = O(n²) : O(j) x O(s) - 2 loops
# allowa duplicates
count = 0
for i in jewels:
    if i in stones:
        count += stones.count(i)
print(count)

#----------------------------------------------------
#2114. Maximum Number of Words Found in Sentences
#Time complexity = O(n)

sentences = ["alice and bob love leetcode", "i think so too", "this is great thanks very much"]
res=0
for i in sentences:
  a = i.split(" ")
  res = max(res, len(a))
  #if len(a)>res:
  #  res=len(a)
print(res) 
    
# T.C = O(n), S.C = O(1)    
arr =[23,94,43,54,65,96,7,78,58,56,45,32,45]
ans=0
for i in arr:
    ans= max(ans, i) # returns the maximum value between ans and i
print(ans)

#----------------------------------------------------
#  ------>BOILER CODES<--------

# Boiler code for matrix problems and T.C = O(n²)
mat = [[3,4,5],[6,7,8],[9,10,11],[5,6,8]]
r=len(mat)
c=len(mat[0])

for i in range(r):
    for j in range(c):
        print(mat[i][j])

#----------------------------------------------------
#121. Best Time to Buy and Sell the Stocks
#Time complexity = O(n²)

prices = [7,1,5,3,6,4]
n=len(prices)
ans=0
for i in range(n):
    for j in range(i+1,n):
        # print(i,j)
        temp = prices[j]-prices[i]
        ans=max(ans, temp)
print(ans)
 
#OR :- T.C = O(n)

mini = prices[0]
ans = 0
for i in range(1, len(prices)):
    mini = min(mini, prices[i]) # Lowest price seen so far
    ans = max(ans, prices[i] - mini) # Best profit if sold today
print(ans)

#-----------------------------------------
# check's the left side elements smallest number comparing to i- loction : logic/ base code 

li =[3,5,6,2,8,9]
mini = li[0]
for i in range(1,len(li)):
    print(mini)
    mini = min(mini, li[i]) 
print(mini)

#-----------------------------------------
#2016. Maximum Difference Between Increasing Elements
# Brute force solution for leet code problem  2016 with the T.C = O(n²)

nums = [9,4,3,2]
ans=-1 # if ans is in neg returns -1
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[j] > nums[i]:
            #print(nums[j] , nums[i])
            ans = max(ans, nums[j] - nums[i])
print(ans)


# optimized solution which is in T.C =O(n)
nums = [9,4,3,2]
mini = nums[0]
ans = -1 # if ans is in neg returns -1
for i in range(1, len(nums)):
    if nums[i] > mini: # nums[j] > nums[i] condition: to find required pair.
        ans = max(ans, nums[i] - mini)
    mini = min(mini, nums[i])
print(ans)

#-----------------------------------------

