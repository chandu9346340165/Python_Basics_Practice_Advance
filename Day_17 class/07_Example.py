class mobile():
    def __init__(self,brand,price):
        self.brand = brand
        self.price = price

    def display(self):
        print("The mobile brand is : ",self.brand)
        print("The mobile price is : ",self.price)

M = mobile("vivo",20000)
M.display()

