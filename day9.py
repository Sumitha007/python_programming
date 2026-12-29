# class Bike_delivery:
#     def calculate_deliver(self,distance):
#         return distance*10

# class Car_delivery:
#     def calculate_deliver(self,distance):
#         return distance*20

# class Cycle_delivery:
#     def calculate_deliver(self,distance):
#         return distance*8
# print("Enter your Name:")
# name = input()
# print("What do you want to deliver:")
# order = input()
# print("Enter Prize:")
# prize = int(input())
# print("Enter Distance:")
# distance = int(input())
# print("Which ride do you need:(Bike,Car or Cycle)")
# ride = input()
# if ride == "Bike" or ride == "bike":
#     R1 = Bike_delivery()
#     print("Amount:",R1.calculate_deliver(distance)+prize)
# elif ride == "Car" or ride =="car":
#     R2 = Car_delivery()
#     print("Amount:",R2.calculate_deliver(distance)+prize)
# elif ride == "Cycle" or ride =="cycle":
#     R3 = Cycle_delivery()
#     print("Amount:",R3.calculate_deliver(distance)+prize)
# else:
#     print("Invalid Input")

# # method overloading python doesn't support method overwriting

# class Calculator:
#     def add(self, *args):
#         return sum(args)

# obj = Calculator()

# print(obj.add(10, 20))
# print(obj.add(10, 20, 30))
# print(obj.add(10, 20, 30, 40))


# Initilaize
from abc import ABC, abstractmethod

class Transfer(ABC):
    @abstractmethod
    def transfer(self):
        pass
class Gpay(Transfer):
    def transfer(self,amount):
        print("Amount transfer Successfully",amount)
class phonepe(Transfer):
    def transfer(self,amount):
        print("Amount transfer Successfully",amount)

BA1 = Gpay()
BA1.transfer(5000)