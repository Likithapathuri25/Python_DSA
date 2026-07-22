with open("file1.txt","w") as file:#'w' is write operation
    file.write("hello world")
with open("file1.txt","r") as file:#'r' is read operation
    print(file.read())
with open("file1.txt","a") as file:
    file.write("\npython programing")#'a' is append operation used to add

#task-1
while True:
    try:
        a=int(input("enter the number:"))
        print(a)
        break
    except ValueError as e:
        print(e)

#TASK-2
l=[1,2,3,4,5,6,7,8,9,10]
try:
    print(a[10])
except IndexError as e:
    print(e)