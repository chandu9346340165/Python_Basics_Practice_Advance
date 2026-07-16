class onlinecourse():
    def __init__(self,course_name , duration , fee):
        self.course_name = course_name
        self.duration = duration
        self.fee = fee

    def scholorship(self):
        print(self.fee*0.8)

o = onlinecourse("python","3 months",10000)
o.scholorship()