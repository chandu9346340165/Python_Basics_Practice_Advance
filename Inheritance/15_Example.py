# multiple inheritance inheritance
class Father:
    def __init__(self):
        self.fatherName = "subash"

class Mother:
    def __init__(self):
        self.MotherName = "savitri"
 

class child(Father, Mother):
    def __init__(self):
        Father.__init__(self)
        Mother.__init__(self)

    def display(self):
        print("Father Name : ",self.fatherName)
        print("Mother Name : ", self.MotherName)

c = child()
c.display()
