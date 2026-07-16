class battery:
    def __init__(self, capacity):
        self.capacity = capacity

    def show(self):
        print(f"capacity : ",self.capacity)

class mobile:
    def __init__(self,capacity):
        self.mobile_Name = input("Enter mobile name : ")
        self.model = input("Enter Model : ")
        self.colour = input("Enter colour : ")
        self.price = input("Enter price : ")
        self.battery = battery(capacity)

    def show_details(self):
        print("Mobile Name : ",self.mobile_Name)
        print(f"Model : {self.model}")
        print(f"colour : {self.colour}")
        print(f"price : {self.price}")
        self.battery.show()

m = mobile("5000mah")
m.show_details()

