# student HAS - A address

class Address:
    country = "india"

    def __init__(self, city, state):
        self.state = state
        self.city = city

    def display(self):
        print("city : ", self.city)
        print("state : ", self.state)
        print("country : ",Address.country)

class student:
    college = "chaitanya engineering college"

    def __init__(self, name, roll_number,city,state):
        self.name = name 
        self.roll_number = roll_number
        self.address = Address(state, city)

    def display_details(self):
        print(f"Name : {self.name}")
        print(f"Roll_number : {self.roll_number}")
        print(f"college name : {student.college}")
        self.address.display()

s = student("chandu", 90, "vishakapatanam", "Andhra pradesh")
s.display_details()


     