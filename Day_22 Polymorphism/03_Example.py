class vehicle:
    def start(self):
        print("vehicles starts engine in different types")

class car(vehicle):
    def start(self):
        print("car would start by key")

class bike(vehicle):
    def start(self):
        print("bike should start self mode")

vehicles = [car(), bike()]

for i in vehicles:
    i.start()