"""
A
AB
ABC
ABCD
ABCDE
"""

"""
chr() function, which converts ASCII values to characters.
chr(65) = 'A'
chr(66) = 'B'
chr(67) = 'C'
"""
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(chr(64+j),end=" ")
    print()