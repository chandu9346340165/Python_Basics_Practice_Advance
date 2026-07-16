class Company:
    def __init__(self,company_name,location):
        self.company_name = company_name
        self.location = location
class Employee(Company):
    def __init__(self, emp_id, name, salary,company_name, location):
        super().__init__(company_name, location)
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

class manager(Employee):
    def __init__(self,emp_id, name, salary, company_name, location,team_size,bonous):
        super().__init__(emp_id, name, salary, company_name, location)
        self.team_size = team_size
        self.bonous = bonous

    def calculate_total_salary(self):
        self.total_salary = self.salary + self.bonous 

    def display(self):
        print("emp id       : ", self.emp_id)
        print("Name         : ", self.name)
        print("salary       : ", self.salary)
        print("company-name : ", self.company_name)
        print("Location     : ", self.location)
        print("team-size    : ", self.team_size)
        print("bonous       : ", self.bonous)
        print("total_salary : ", self.total_salary)       


m = manager(101, "chandu", 30000, "infosis", "banglore", 8, 5000)
m.calculate_total_salary()
m.display()



        