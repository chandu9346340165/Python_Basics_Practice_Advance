class employee:
    def salary(self):
        print("salary is 30000")

class manager(employee):
    def bonus(self):
        print("bonus is 5000")

m = manager()
m.bonus()
m.salary()