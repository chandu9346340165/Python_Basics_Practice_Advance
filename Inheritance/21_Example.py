# Hybrid inheritance
class person:
    def __init__(self, name, age):
        self.name = name 
        self.age = age

class student(person):
    def __init__(self, name, age, roll):
        person.__init__(self, name, age)
        self.roll = roll

class Employee(person):
    def __init__(self, name, age, emp_id):
        person.__init__(self, name,age)
        self.emp_id = emp_id

class teaching_assistance(student, Employee):
    def __init__(self, name, age, roll, emp_id, subject):
        student.__init__(self, name, age, roll)
        Employee.__init__(self, name, age, emp_id)
        self.subject = subject

    def display(self):
        print("name    : ", self.name)
        print("age     : ", self.age)
        print("roll    : ", self.roll)
        print("emp_id  : ", self.emp_id)
        print("subject : ", self.subject)
      


t = teaching_assistance("chandu", 21, 90, 10123, "maths")
t.display()