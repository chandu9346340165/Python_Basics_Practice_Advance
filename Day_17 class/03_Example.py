class car:
    def __init__(self , brand , model):
        self.brand = brand
        self.model = model

c1 = car("toyoto","xs")
c2 = car("benze","Q7")
print(c1.brand , c1.model)
print(c2.brand , c2.model)