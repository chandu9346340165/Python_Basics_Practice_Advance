class employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display(self):
        print("name "+self.name)
        print("salary ", self.salary)

e = employee("chandu",50000)
e.display()