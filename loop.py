# for loop sytax:
# for variable in sequence:
#     code block to be executed
# range(start, stop, step)

# for i in range(5):
#     print("Hello World")

# n = 10
# for i in range(n):
#     print("5 x", i+1, "=", 5*(i+1))

# n = int(input())
# sum = 0
# for i in range(n+1):
#     sum += i
# print (sum)

# while loop syntax:
# while condition:  
#     code block to be executed
# Increment/Decrement statement

# i = 10
# while i>0:
#     print(i)
#     i -= 1

# n = 5
# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print("*", end=" ")
#     print()

n = 5
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==5:
            print("sumitha", end=" ")
        elif j==1 or j==5:
            print("sumitha", end=" ")
        else:
            print("       ", end=" ")
    print()