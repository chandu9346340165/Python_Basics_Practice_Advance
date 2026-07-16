class vehicle:
    def move(self):
        print("vehicle is moving")

class car(vehicle):
    def fuel_type(self):
        print("cat uses petrol")

c = car()
c.move()
c.fuel_type()