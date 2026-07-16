class vehicle:
    def start(self):
        print("vehilces are starts")

class car(vehicle):
    def start(self):
        super().start()
        print("car starts")
c = car()
c.start()
