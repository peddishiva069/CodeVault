
#Solution for: 160. Job Sequencing in TUF
class Solution:
    def JobScheduling(self, Jobs):
        #your code goes here
        Jobs.sort(key=lambda x: x[2], reverse=True)
        max_deadline = max(job[1] for job in Jobs)
        slots = [-1] * (max_deadline + 1)
        count = 0
        profit = 0
        for job_id, deadline, job_profit in Jobs:
            for slot in range(deadline, 0, -1):
                if slots[slot] == -1:
                    slots[slot] = job_id
                    count += 1
                    profit += job_profit
                    break
        return count, profit


# time complexity = O(N log N + N*D) ---> worst case O(n^2)
# space complexity =O(D) ---> O(n)

#----------------------------------------
Jobs = obs = [ [1, 4, 20] , [2, 1, 10] , [3, 1, 40] , [4, 1, 30] ]

Jobs.sort(key=lambda x: x[2], reverse=True)
max_deadline = max(job[1] for job in Jobs)
slots = [-1] * (max_deadline + 1)
count = 0
profit = 0
for job_id, deadline, job_profit in Jobs:
    for slot in range(deadline, 0, -1):
        if slots[slot] == -1:
            slots[slot] = job_id
            count += 1
            profit += job_profit
            break
print( count, profit)

