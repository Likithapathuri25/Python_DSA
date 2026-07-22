n=5
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()
#right angled triangle
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()
#inverted right angled triangle
for i in range(n):
    for j in range(n-i):
        print("*",end=" ")
    print()
#diamond pattern 
n = 5
# Upper part
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
# Lower part
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))
n=5
for i in range(n):#i=0
    for j in range(n-i-1):#4 rows,4 spaces
        print(" ",end="")
    for k in range(2*i+1):#1 star
        print("*",end="")
    print()
for i in range(n-2,-1,-1):
    for j in range(n-i-1):
        print(" ",end="")
    for k in range(2*i+1):
        print("*",end="")
    print()
#Armstrong number
n=int(input("enter a number:"))
temp=n
sum=0
while temp>0:
    digit = temp%10
    sum += digit**3
    temp //= 10
if sum == n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
#Hollow square pattern
n=5
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" " )
    print()
