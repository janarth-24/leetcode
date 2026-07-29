"""
E 
D E 
C D E 
B C D E 
A B C D E
"""
n=5
for i in range(0,n+1):
    for j in range(0,i):
        print(chr(64+n-j),end=" ")
    print()