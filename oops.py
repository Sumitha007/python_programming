# class Student:
#     college = "KITE College"
#     @classmethod
#     def collegename(cls,name):
#         cls.college = name
#     # constructor
#     #  if we create class or method the first word should be "self"


#     def __init__(self,name,age,dept):
#         self.name = name
#         self.age = age
#         self.dept = dept

#     def display(self):
#         print("Name:", self.name)
#         print("Age:",self.age)
#         print("Dept:",self.dept)

#     @classmethod
#     def new_college_name(cls):
#         print(cls.college)

# s1 = Student("Sumitha",17,"AIDS")
# s2 = Student("Abi",19,"AIDS")
# print(s2.name)
# s1.study()


class ATM:
    def __init__(self, name, age, number, balance):
        self.name = name
        self.age = age
        self.number = number
        self.balance = balance

    def deposit(self, amount):
        if amount>=100:
            self.balance += amount
            print("Deposit Successfully")
        else:
            print("Invalid amount")
        

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawed successfully")
        else:
            print("Insufficient balance!")

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Number:",self.number)
        print("Balance:",self.balance)

s1 = ATM("Sumitha", 20, 9876543210, 5000)
s1.deposit(2000)
s1.display()
s1.withdraw(1000)
s1.display()
