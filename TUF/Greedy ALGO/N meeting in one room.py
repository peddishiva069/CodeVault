# N meeting in one room 

start = [1, 3, 0, 5, 8, 5]
end = [2, 4, 6, 7, 9, 9]

# Only maximum number of meeting without meeting order
meetings = []
# meeting is a sorted list of start, end pairs.  
for i in range(len(start)):
  meetings.append((start[i], end[i]))
meetings.sort(key=lambda x: x[1]) 
# x[0] = start time; x[1] = end time.
count = 0
previous_end = -1
for start_time, end_time in meetings: # iteration 
  if start_time > previous_end: # meeting selection condition
    count += 1
    previous_end = end_time
print(count)


# T.C = O(N log N)
# S.C = O(N)


#-----------------------------------

# with meeting number order
meetings = []
for i in range(len(start)):
  meetings.append((start[i], end[i], i+1)) 
  # whereas postions count starts from 1 in python i=0. so, i+1 
meetings.sort(key=lambda x: x[1])
count = 0
previous_end = -1
order =[]
for start_time, end_time, meeting_number in meetings:
  if start_time > previous_end:
    count += 1
    previous_end = end_time
    order.append(meeting_number)
print(count) # returns maximum numberr of meeting taken in a room 
print(order) # returns selected meeting's index numbers into a list order 

T.C = O(N log N)
S.C = O(N)

