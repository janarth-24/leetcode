"""

    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDCBA
"""
n=5
for i in range(1,n+1):
    for j in range(0,n-i):
        print(" ",end="")
    for k in range(1,i+1):
        print(chr(64+k),end='')
    for l in range(1,i):
        print(chr(64+l),end='')
    print()