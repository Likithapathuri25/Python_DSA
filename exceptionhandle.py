x=int(input("enter a number:"))
y=int(input("enter a number:"))
try:
    print(x/y)
except ZeroDivisionError as e:#if try execute then except executes then finally executes
    print(e)
except ValueError as e:
    print(e)
finally:
    print("done")#executes nd end the databases

for i in range(5):
    print(i)
    if i==4:
        break
        print(i)
else:
    print("done")

try:
    a=int(input("enter a number:"))
    print(a)
except ValueError as e:
    print(e)
else:
    print("done")#if except executes, else dont executes

a=int(input("enter a number:"))
if a < 0:
    raise ValueError("number is negative")#if te number is negtive then it will raise the error
else:
    print(a)
