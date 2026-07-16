# create a train ticket

class trainticket():
    def __init__(self,name,price):
        self.name = name
        self.price = price

    def discount(self):
        self.price -= self.price/10
        print(self.price)

t = trainticket("chandu",500)
t.discount()