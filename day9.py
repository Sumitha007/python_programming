class Bike_delivery:
    def calculate_deliver(self,distance):
        return distance*10

class Car_delivery:
    def calculate_deliver(self,distance):
        return distance*20

class Cycle_delivery:
    def calculate_deliver(self,distance):
        return distance*8
print("Enter your Name:")
name = input()
print("What do you want to deliver:")
order = input()
print("Enter Prize:")
prize = int(input())
print("Enter Distance:")
distance = int(input())
print("Which ride do you need:(Bike,Car or Cycle)")
ride = input()
if ride == "Bike" or ride == "bike":
    R1 = Bike_delivery()
    print("Amount:",R1.calculate_deliver(distance)+prize)
elif ride == "Car" or ride =="car":
    R2 = Car_delivery()
    print("Amount:",R2.calculate_deliver(distance)+prize)
elif ride == "Cycle" or ride =="cycle":
    R3 = Cycle_delivery()
    print("Amount:",R3.calculate_deliver(distance)+prize)
else:
    print("Invalid Input")




