class rectangle:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        print("area of rectangle :",self.length*self.breadth)

r = rectangle(4,4)
r.area()