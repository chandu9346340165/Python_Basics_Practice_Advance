class student:

    class address:
        def __init__(self,city):
            self.city = city

        def display(self):
            print("City : ", self.city)

addr = student.address("vishakapatnam")
addr.display()