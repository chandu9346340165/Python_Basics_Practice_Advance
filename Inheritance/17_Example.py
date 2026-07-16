class Account:
    def __init__(self,account_number,balance):
        self.account_number = account_number 
        self.balance = balance

class customer:
    def __init__(self, cus_name, phone):
        self.cus_name = cus_name
        self.phone = phone

class saving_account(Account, customer):
    def __init__(self,account_number, balance, cus_name, phone,intrest_rate):
        Account.__init__(self, account_number, balance)
        customer.__init__(self, cus_name, phone)
        self.intrest_rate = intrest_rate

    def calculate_intrest(self):
        intrest = (self.balance * self.intrest_rate)/100 
        return intrest

    def display(self):
        print("account_number : ", self.account_number)
        print("balanc         : ", self.balance)
        print("cus_name       : " ,self.cus_name)
        print("phone          : ", self.phone)
        print("intrest        : ", self.calculate_intrest())

s =saving_account(152265814,50000,"chandu",9346340165, 6)
s.calculate_intrest()
s.display()

      

