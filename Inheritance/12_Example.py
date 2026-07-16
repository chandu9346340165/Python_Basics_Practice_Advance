class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class student(person):
    def __init__(self,name,age,roll_no):
        super().__init__(name,age)
        self.roll_no = roll_no

class EngineeringStudent(student):
    def __init__(self, name, age, roll_no, Branch, percentage):
        super().__init__(name, age, roll_no)
        self.Branch = Branch
        self.percentage = percentage

    def display(self):
        print("Name         : ",self.name)
        print("age          : ", self.age)
        print("roll_no      : ",self.roll_no)
        print("Branch       : ", self.Branch)
        print("percentage   : ",self.percentage,"%")

E = EngineeringStudent("chandu", 21, 90, "CSE", 90)
E.display()
