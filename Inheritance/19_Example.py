# hierarchical inheritance
class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

class student(person):
    def __init__(self,name,age,roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no

    def display(self):
        print(self.name,self.age, self.roll_no)

class Teacher(person):
    def __init__(self, name, age, subject):
        super().__init__(name,age)
        self.subject = subject

    def display(self):
        print(self.name,self.age, self.subject)

s = student("chandu",21,90)
t = Teacher("pavan satish", 40, "hindi")

s.display()
t.display()