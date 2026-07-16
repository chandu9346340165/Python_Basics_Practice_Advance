class bankaccount():
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def show_balance(self):
        print(self.name,self.balance)

b1 = bankaccount("chandu",50000)
b2 = bankaccount("ravi",60000)

b1.show_balance()
b2.show_balance()