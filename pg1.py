class Student():
    age="12 yrs"
    height="12 cm"
    
    @staticmethod
    def good():
        print("hello")

        
obj=Student()
obj.age="15 yrs"
print(obj.age)
obj.good()