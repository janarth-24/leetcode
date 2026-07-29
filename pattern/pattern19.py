"""

**********
****  ****
***    ***
**      **
*        *
*        *
**      **
***    ***
****  ****
**********
"""
n=5
for i in range(n):
    for j in range(n-i,0,-1):
        print("*",end="")
    for k in range(0,2*i):
        print(" ",end="")
    for l in range(n-i,0,-1):
        print("*",end="")
    print()
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end="")
    for k in range(0,2*(n-i)):
        print(" ",end="")
    for l in range(i,0,-1):
        print("*",end="")
    print()