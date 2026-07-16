class vehicle:
    def start(self):
        print("vehicle is starting")

class car(vehicle):
    def drive(self):
        print("car is driving")

class electicCar(car):
    def charge(self):
        print("charging battery")

e = electicCar()
e.start()
e.drive()
e.charge()
