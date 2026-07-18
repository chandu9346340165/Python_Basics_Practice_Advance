# operator overloading
class student:
    def __init__(self,marks):
        self.marks = marks

    def __add__(self, other):
        return self.marks + other.marks
    
a = student(85)
a1 = student(90)


print(a + a1)