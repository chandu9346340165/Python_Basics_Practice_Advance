class engine:
    def __init__(self, Hourse_power, Torque):
        self.Hourse_power = Hourse_power
        self.Torque = Torque
        
    def display(self):
        print(f"Hourse power : {self.Hourse_power}")
        print(f"Torque : {self.Torque}")

class car:
    def __init__(self, name, colour, brand, Hourse_power, Torque):
        self.name = name
        self.colour = colour
        self.brand = brand
        self.Hourse_power = Hourse_power
        self.Torque = Torque
        self.engine = engine(Hourse_power, Torque)

    def show_details(self):
        print(f"Name : {self.name}")
        print(F"Colour : {self.colour}")
        print(f"self.brand : {self.brand}")
        
        self.engine.display()

c = car ("TATA", "White", "crete", "185hp", "113.31bphp")
c.show_details()