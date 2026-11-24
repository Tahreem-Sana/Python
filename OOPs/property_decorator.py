class student:
    def  __init__(self,phys,chem,maths):
        self.phys=phys
        self.chem=chem
        self.maths=maths

    # def calculate_percentage(self):
    #    self.percentage = str((self.phys+self.chem+self.maths)/3) + "%"

    @property
    def percentage(self):
        return str((self.phys+self.chem+self.maths)/3) + "%"

stu1 = student(90, 80, 70)
print("the marks of student in physics is:", stu1.phys)
print("the percentage of student is:", stu1.percentage)  # Output: 80.0%

stu1.phys = 86
print("the updated percentage of student is:", stu1.percentage)  # Output: 78.66666666666667%


#gatter and setter are two more detectors 
# that are used to access and update the value of a private attribute. The @property decorator is used to define a getter method, while the @<attribute>.setter decorator is used to define a setter method. This allows for controlled access to the private attribute, allowing for validation or other logic to be applied when getting or setting its value.