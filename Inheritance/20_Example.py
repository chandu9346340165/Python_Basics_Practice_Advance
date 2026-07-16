class vehicle:
    def __init__(self):
        self.brand = input("Enter brnad : ")
        self.model = input("Enter model : ")

class car(vehicle):
    def __init__(self):
        super().__init__()
        self.fuel_type = input("Enter fule_type : ")


    def display(self):
        print("---\n car Details---")
        print("brand     : ", self.brand)
        print("model     : ", self.model)
        print("fuel type : ",self.fuel_type)

class bike(vehicle):
    def __init__(self):
        super().__init__()
        self.milage = int(input("Enter milage : "))

    def display(self):
        print("---\n Bike Details---")
        print("brand     : ", self.brand)
        print("model     : ", self.model)
        print("milage    : ",self.milage)


class bus(vehicle):
    def __init__(self):
        super().__init__()
        self.seating_capacity = int(input("Enter seating capacity : "))

    def display(self):
        print("---\n bus Details---")
        print("brand            : ", self.brand)
        print("model            : ", self.model)
        print("seating_capacity : ",self.seating_capacity)

print("\n---car Details---")
c = car()
print("\n---Bike Details---")
b = bike()
print("\n---Bus Details---")
bu = bus()

c.display()
b.display()
bu.display()


