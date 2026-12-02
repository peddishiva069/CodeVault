#Greedy Algorithm:
#Pattern/Approach sort + two pointers + greedy 

student = [1,4,3,2] 
cookie = [1,3,2,4,5,6,7]

student.sort(), cookie.sort() # sort before compare
count=0
i=0
j=0
while i < len(student) and j < len(cookie):
  if cookie[j] >= student[i]: # greedy
    count += 1 # if Cookie can satisfy a student. 
    i += 1 # move to next student
  j+=1 # move to next cookie 
print(count) 

T.C = O(m log(n) + m log (m) )
S.C = O(1) # auxilary space