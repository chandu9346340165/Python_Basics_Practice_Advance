class ATM():
    def __init__(self,pin,balance):
        self.pin = pin
        self.balance = balance

    def withdraw(self,entered_pin,amt):
        if entered_pin == self.pin:
             self.balance-= amt
             print(self.balance)
        else:
            print("wrong PIN")

A = ATM( 8866,10000)
A.withdraw(8866 ,5000)