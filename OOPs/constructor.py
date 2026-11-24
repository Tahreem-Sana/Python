#constructor is defined as a special method in a class that is
#  automatically called when an object of that class is created.
#  It is used to initialize the attributes of the object and set up any necessary state
#  or behavior. In Python, the constructor method is defined using the `__init__` method.

#init function is a constructor in Python. 
# It is a special method that is automatically called when an object of a class is created.
#  The purpose of the `__init__` method is to initialize the attributes of the object 
# and set up any necessary state or behavior.

#obj attributes > class attributes  

class Student:
    college_name = "punjab clg"
    def __init__(self, name ,marks, age):       #self is a reference to the current instance of the class and is used to access variables that belong to the class.
        self.name = name    #mtlb hr object ka apna alag name hoga, jo us object ke liye define kiya gaya hoga.
        self.marks = marks  #mtlb hr object ka apna alag marks hoga, jo us object ke liye define kiya gaya hoga.
        self.age = age      #mtlb hr object ka apna alag age hoga, jo us object ke liye define kiya gaya hoga.s
        print("This is a constructor method.")

#creating object(instance) of class.
s1 = Student("Amna", 85, 20)
print(s1.name, s1.marks, s1.age)

s2 = Student("Fatima", 90, 22)
print(s2.name)
print(s2.marks)
print(s2.age)

print("college name is: ", Student.college_name)

#default constructor is a constructor that does not take any parameters and
# is used to create an object with default values.

#hum zyada tar aik hi constructor ka use karte hain, 
# lekin agar hum aik class mein multiple constructors define karna chahte hain, 
# to hum usay achieve kar sakte hain by using default arguments or by using class methods.
class Student:

    #default constructor
    def __init__(self):  
        print("adding new student in database") 


    #parameteric constructor.
    def __init__(self, name ,marks, age):       #self is a reference to the current instance of the class and is used to access variables that belong to the class.
        self.name = name
        self.marks = marks
        self.age = age
        print("This is a constructor method.")

#creating object(instance) of class.
s1 = Student("Amna", 85, 20)
print(s1.name)
print(s1.marks)
print(s1.age)

s2 = Student("Fatima", 90, 22)
print(s2.name)
print(s2.marks)
print(s2.age)




