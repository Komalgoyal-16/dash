class Employee:
    company = "Microsoft"

    def __init__(self,name,salary,pincode):
        self.name=name
        self.salary=salary
        self.pincode=pincode

p = Employee(12000000,"abc",110092)
print(p.salary ,p.name, p.pincode)
        
