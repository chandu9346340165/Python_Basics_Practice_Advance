# method overloading using Default argument
class calculator:
    def add(self, a,b,c = 0):
        return a+b+c
    
cal = calculator()
print(cal.add(2,3))
print(cal.add(2,3,4))