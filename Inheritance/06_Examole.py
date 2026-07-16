class person:
    def __init__(self, name):
        self.name = name

class student(person):
    def __init__(self,name, roll):
        super().__init__(name)
        self.roll = roll

    def display(self):
        print("name :", self.name)
        print("roll :",self.roll)

p = student("chandu",90)
p.display()