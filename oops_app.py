from abc import ABC,abstractmethod
class bankaccount(ABC):
    def __init__(self,name,account_number,balance):
        self.name = name 
        self.account_number = account_number
        self.balance = balance
        self.transaction = []

    def withdraw(self,amount):
        if amount>self.balance:
            print("Invalid Amount")
        else:
            self.balance = self.balance-amount
            print("Withdraw Successful")
            self.transaction.append(f"withdraw amount : {amount}")
        

    def deposit_money(self,amount):
        self.balance = self.balance+amount
        print("Deposit Successful")
        self.transaction.append(f"Deposit amount: {amount}")


    def get_balance(self):
        print("Balance:", self.balance)

    def display_details(self):
        print("Name:",self.name)
        print("Account_number:",self.account_number)
        print("Balance:",self.balance)

    def show_transaction(self):
        print("======Transaction History=======")
        for i in range(len(self.transaction)):
            print( self.transaction[i])

    @abstractmethod
    def calculate_interest(self):
        pass

class SavingsAccount(bankaccount):
    def calculate_interest(self):
        interest = (self.balance*4)/100
        print("Saving Interest:",interest)

class CurrentAccount(bankaccount):
    def calculate_interest(self):
        interest = 0
        print("Current Interest:",interest)

s1 = SavingsAccount("Sumitha", 12345, 10000)
s1.display_details()
s1.calculate_interest()
s1.deposit_money(500)
s1.show_transaction()

# c1 = CurrentAccount("Priya", 67890, 20000)
# c1.display_details()
# c1.calculate_interest()




