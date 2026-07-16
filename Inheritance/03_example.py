class person:
    def speak(self):
        print("a person can speak")

class student(person):
    def study(self):
        print("student is studying")

s = student()
s.speak()
s.study()