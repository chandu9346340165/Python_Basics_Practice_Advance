class employee():
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def increase(self):
        print(self.name , self.salary + self.salary/10)

e = employee("chandu",50000)
e.increase()
