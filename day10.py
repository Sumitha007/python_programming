# try:
#     a = 19
#     b = 10
#     print(a//b)
# except:
#     print("Can't divide by zero")

# try:
#     a = 100
#     b = int(input("Enter a number"))
#     print(a/b)
# except ZeroDivisionError:
#     print("Can't divide by zeroo")

# try:
#     num = [1,2,3,4,5]
#     index = int(input("enter index:"))
#     print(num[index])
# except IndexError as e:
#     print("Index error", e)
# except ValueError as e:
#     print("Value error :", e)

# au_username = "sumitha"
# au_password = 3455

# try:

#     username = input("Enter your name:")
#     password = int(input("Enter your password:"))
#     if username == au_username and password==au_password:
#         print("Login Successful")
#     else:
#         print("login failed")
# except ValueError :
#      print("Invalid input: Please enter numbers only for password.")

# balance = 10010
# try:
#     withdraw = int(input("Enter a amount:"))
#     if withdraw>balance:
#         print("Insufficient Balance")
#     else:
#         balance -= withdraw
#         print("Withdraw Successful")
# except:
#     print("Value error")

# age = 17
# try:
#     if age<18:
#         raise ValueError("age must be 18")
# except ValueError as e:
#     print("Invalid ",e)
# else:
#     print("eligible to vote")

# age = 17
# if age<18:
#     raise ValueError("age must be 18")
# print('eligible to vote')





