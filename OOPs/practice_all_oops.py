#define a circle class to create a circle with radius r using the constructor .
# define an area() method of the class which calculate the area of the circle.
#define a perimeter() method of the class which calculate the perimeter of the circle.

class circle:
    def __init__(self,radius):  #constructor to initialize the radius of the circle
        self.radius=radius

    def area(self):
        return (22/7) * self.radius ** 2

    def perimeter(self):
        return 2 * (22/7) * self.radius

num1 = circle(21)
print("Area of circle:", num1.area())  # Output: Area of circle: 1385.142857142857
print("Perimeter of circle:", num1.perimeter())  # Output: Perimeter of circle: 131.42857142857142


#define an employee class with attributes role,department role,department &salary.
#also has show_details() method to display the details of the employee.
#create an engineer class that inherit from emoployee & has additional attributes :name&age.

class employee:
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary

    def show_details(self):
        print("Role:", self.role)
        print("Department:", self.department)
        print("Salary:", self.salary)

# Example usage:
# emp1 = employee("Manager", "IT", 50000)
# emp1.show_details()

class engineer(employee):
    def __init__(self,name,age):
        super().__init__("Engineer", "Engineering", 70000)  # Call the parent class constructor with default values
        self.name = name
        self.age = age

eng1 = engineer("musk",30)
eng1.show_details()


#program to create a  class called order which stores item & its price. 
#use dunder function __gt__() to convey that:
# order1>order2 if order1's price is greater than order2's price.

class order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, other):
        return self.price > other.price
    
# Example usage:
order1 = order("chips", 100)
order2 = order("ice cream", 150)
print(order1 > order2)  # Output: False