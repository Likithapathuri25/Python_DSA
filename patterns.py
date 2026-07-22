"""n=5
for i in range(n):
    for j in range(n):
        print("*" ,end="")
    print()
n=int(input())
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
print() """
A=int(input())
for i in range(A):
    for j in range(i+2):
        print("*",end=" ")
    print()


