#polymorphism is the ability of an object to take many forms. The most common use of polymorphism in OOPs is when a parent class reference is used to refer to a child class object.
#agar aik cheez ko mukhtalif shakal mein dikhaya ja sakta hai to use polymorphism kehte hain.
#OOPs mein polymorphism ka sabse aam istemal tab hota hai jab parent class ka reference child class
#ke object ko refer karta hai.

#best example of polymorphism is method overriding. Method overriding is an ability of any object-oriented programming language that allows a subclass or child class to provide a specific implementation of a method that is already provided by one of its super-classes or parent classes.
# print(1+2)  # Output: 3
# print(type(1+2))  # Output: <class 'int'>

# print("1"+"2")  # Output: 12 #concatenation of strings

# print("tahreem"+ "sana") # Output: tahreemsana #concatenation of strings
# print(type("tahreem"+ "sana"))  # Output: <class 'str'>

# print([1,2,3] + [4,5,6])  # Output: [1, 2, 3, 4, 5, 6] #merge
# print(type([1,2,3] + [4,5,6]))  # Output: <class 'list'>

#when same operators is allowed to have different meaning based on the context, it is known as operator overloading. In Python, we can overload operators using special methods. For example, the + operator can be overloaded to perform addition for numbers and concatenation for strings.   

#its implicit overloading, because we are not defining any new method, we are just using the existing method in different context.

#program to demonstrate polymorphism in Python
class complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def showNumber(self):
        print(self.real,"i +" , self.imag,"j")

    def __add__ (self,num2):
        newReal= self.real + num2.real
        newImag= self.imag + num2.imag
        return complex(newReal, newImag)
    
    def __sub__ (self,num2):
        newReal= self.real - num2.real
        newImag= self.imag - num2.imag
        return complex(newReal, newImag)

num1 = complex(2, 3)
num2 = complex(5, 6)
num1.showNumber()  # Output: 2 i + 3 j
num2.showNumber()  # Output: 5 i + 6 j

num3 = num1 + num2
num3.showNumber()  # Output: 7 i + 9 j

num4 = num1 - num2
num4.showNumber()  # Output: -3 i + -3 j

#we use dunder functions to overload operators in Python.
#  Dunder functions are special methods that have double underscores at the beginning 
# and end of their names. For example, the `__add__` method is used to overload the + operator.

