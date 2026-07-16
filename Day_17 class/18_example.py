class shoppingCart():
    def __init__(self,name, quantity,price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def totalbill(self):
        print(self.quantity * self.price)

s = shoppingCart("book",3,500)
s.totalbill()