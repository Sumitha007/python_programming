
class ATM:
    def __init__(self,pin,balance):
        self.pin = pin
        self.balance = balance

    def withdraw(self,amount,pin):
        if pin == self.pin:
            if amount<=self.balance:
                self.balance = self.balance-amount
                print("Withdrawal Successful")
            else:
                print("Invalid Amount")
        else:
            print("Invalid Pin")
            
    def viewbalance(self,pin):
        if pin == self.pin:
            print("Balance:",self.balance)
        else:
            print("Invalid Pin")
s1 = ATM(2345,5000)
s1.withdraw(600,2345)
s1.viewbalance(2345)

