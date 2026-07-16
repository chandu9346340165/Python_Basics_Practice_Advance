class book:

    class author:
        def __init__(self,book_name,name,phone_number,):
            self.book_name = book_name
            self.name = name
            self.phone_number = phone_number

        def show_details(self):
            print("Book name : ",self.book_name)
            print("Name : ",self.name)
            print("Phone_number : ",self.phone_number)
            
c = book.author("python", "SURESH SUNDRADASU S RAMA SREE",9346340125)
c.show_details()