
class Doctor:
    def __init__(self, name, age, mobile_number):
        self.__name = name
        self.__age = age
        self.__mobile_number = mobile_number
        self.__appointment_status = "Not Booked"
        self.__slot = 0

    def appointment(self, option):
        if option == 1:
            g = General_doctor(self.__name, self.__age, self.__mobile_number)
            slot = g.select_slot()
            if slot:
                self.__slot = slot
                self.__appointment_status = "Booked"
        elif option == 2:
            s = Special_doctor(self.__name, self.__age, self.__mobile_number)
            slot = s.select_slot()
            if slot:
                self.__slot = slot
                self.__appointment_status = "Booked"
        else:
            print("Invalid Doctor Option")

    def cancel_appointment(self):
        print("======== Appointment Cancellation ========")
        if self.__appointment_status == "Booked":
            name = input("Enter your name: ")
            if name == self.__name:
                slot = int(input("Enter your slot: "))
                if slot == self.__slot:
                    self.__appointment_status = "Cancelled"
                    self.__slot = 0
                    print("Slot Cancelled Successfully")
                else:
                    print("Invalid Slot")
            else:
                print("Patient Name Does Not Match")
        else:
            print("No Active Appointment")

    def view_details(self):
        print("======== Patient Details ========")
        print("Name:", self.__name)
        print("Age:", self.__age)
        print("Mobile Number:", self.__mobile_number)
        print("Appointment Status:", self.__appointment_status)
        if self.__appointment_status == "Booked":
            print("Booked Slot:", self.__slot)

class General_doctor(Doctor):
    def select_slot(self):
        print("======== General Doctor ========")
        print("Select Slot:")
        print("1. 9.00 am to 10.00 am")
        print("2. 10.00 am to 11.00 am")
        print("3. 2.00 pm to 3.00 pm")
        print("4. 3.00 pm to 4.00 pm")

        slot = int(input("Enter your slot: "))
        if slot in range(1, 5):
            print("Slot Confirmed, slot number is", slot)
            print("Consultancy Charge: 200")
            return slot
        else:
            print("Select only available slot")
            return 0

class Special_doctor(Doctor):
    def select_slot(self):
        print("======== Special Doctor ========")
        print("Select Slot:")
        print("1. 9.00 am to 10.00 am")
        print("2. 10.00 am to 11.00 am")
        print("3. 2.00 pm to 3.00 pm")
        print("4. 3.00 pm to 4.00 pm")
        slot = int(input("Enter your slot: "))
        if slot in range(1, 5):
            print("Slot Confirmed, slot number is", slot)
            print("Consultancy Charge: 400")
            return slot
        else:
            print("Select only available slot")
            return 0

name = input("Enter your name: ")
age = int(input("Enter your age: "))
mobile_number = int(input("Enter your mobile number: "))
d = Doctor(name, age, mobile_number)

while True:
    print("\n======== Doctor Appointment System ========")
    print("1. Book Appointment")
    print("2. Cancel Appointment")
    print("3. View Patient Details")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("\nSelect Doctor:")
        print("1. General Doctor")
        print("2. Special Doctor")
        option = int(input("Enter your option: "))
        d.appointment(option)
    elif choice == 2:
        d.cancel_appointment()
    elif choice == 3:
        d.view_details()
    elif choice == 4:
        print("Thank you!")
        break
    else:
        print("Invalid Choice")
