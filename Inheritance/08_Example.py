class employee:
    def work(self):
        print("employee is working")

class developer(employee):
    def code(self):
        print("developer is developing")

d = developer()
d.work()
d.code()