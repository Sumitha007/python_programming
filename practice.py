
# try:
#     balance = int(input("Enter a balance:"))
#     withdraw = int(input("Enter amount to withdraw:"))
#     if withdraw<0:
#         raise ValueError("Withdrawal amount should be greater than zero")
#     if withdraw<balance:
#         print("Withdrawal successful")
#     else:
#         print("insufficient Balance")
# except ValueError as e:
#     print("Value Error:",e)

# try:
#     marks = int(input("Enter Mark: "))
#     if marks<0 or marks>100:
#         raise ValueError("Mark should be greater than zero and less than 100")
#     else:
#         print("Mark:",marks)
# except ValueError as e:
#     print("ValueError :",e)
total = 0
try:
    prize =int(input("Enter a product prize: "))
    qty = int(input("Enter the quantity of product: "))
    if prize<0:
        raise ValueError("Prize should be greater than 0")
    if qty<0:
        raise ValueError("Quantity should be greater than 1")
    if prize>0 and qty>0:
        total = prize*qty
except ValueError as e:
    print("Value Error: ", e)
finally:
    print("Total: ", total)



    