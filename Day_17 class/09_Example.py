class student():
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def check(self):
        if self.marks >= 40:
            print("pass")
        else:
            print("fail")

s = student("chandu ",39)
s1 = student("ravi",70)

s.check()
s1.check()
