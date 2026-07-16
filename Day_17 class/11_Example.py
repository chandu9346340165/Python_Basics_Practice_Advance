class circle():
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        print(3.14*self.radius**2)

c = circle(7)
c.area()