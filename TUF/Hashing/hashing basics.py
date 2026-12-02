s= "WEDF45678GBNMpoiuj45678hgvc45678WEDpoiujhgvcFG45678BNM(*&^poiujhgvc%$)WEDF45678GBNM"
q = ["4","W","o","p","7","8","C"]

hl = [0]*127
for ch in s:
  ascii_val = ord(ch)
  hl[ascii_val] += 1
for ch in q:
  ascii_val = ord(ch)
  print(ch,hl[ascii_val])
  
  
