class account():
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def deposite(self):
        self.balance += 5000
        print("total amount after deposite =",self.balance)

    def withdraw(self):
        self.balance -= 6000
        print("total amount after withdraw = ", self.balance)

a = account("chandu",50000)
a.deposite()
a.withdraw()