class college():
    college_name = "chaitanya engineering college"
    def __init__(self,student_name , branch):
        self.student_name = student_name
        self.branch = branch

    def display(self):
        print(self.student_name , self.branch , college.college_name)

c = college("chandu","cse")
c.display()