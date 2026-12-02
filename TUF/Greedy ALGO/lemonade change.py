bills = [5, 10, 5, 10, 20]
# Number of $5 and $10 bills currently available
five = 0
ten = 0
ans = True
# Process customers in the order they arrive
for bill in bills:
    # Customer pays $5
    if bill == 5:
        # No change is required
        five += 1
    # Customer pays $10
    elif bill == 10:
        # We must give back $5
        if five == 0:
            # No $5 bill available for change
            ans = False
        # Use one $5 bill as change
        five -= 1
        # Keep the customer's $10 bill
        ten += 1
    # Customer pays $20
    else:
        # We need to return $15
        #
        # Prefer $10 + $5
        # because this preserves more $5 bills
        if ten > 0 and five > 0:
            ten -= 1
            five -= 1
        # Otherwise, try three $5 bills
        elif five >= 3:
            five -= 3
        # Neither combination can make $15
        else:
            ans = False
# Every customer received the correct change
print(ans) #o/p = False

T.C = O(n)
S.C = O(1)

# solution code
class Solution:
    def lemonadeChange(self, bills):
        five = 0
        ten = 0
        for bill in bills:
          if bill == 5:
            five +=1
          elif bill == 10:  
            if five == 0:
              return False
            five -=1
            ten +=1
          else:
            if ten > 0 and five >0:
              ten -=1
              five -=1
            elif five >=3:
              five -=3
            else:
              return False
        return True
