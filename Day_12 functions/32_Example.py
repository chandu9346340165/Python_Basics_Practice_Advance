# **Kwargs 

def student(**details):

    for key, value in details.keys():
        print(key, ":", value)

student(name = "chandu", age = 21, Branch = "CSE")