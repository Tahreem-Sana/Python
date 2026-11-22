#function is defined using def keyword that perfoam a specific task and return a value. It can take input arguments and return output values. Functions help in code reusability and modularity.
#like loop rupeat but finction ko agr aik bar likh diya to usko bar bar call kr skty h. Functions can be defined with or without parameters and can return values or not.

#function for calculate sum
def calculate_sum(a, b):
    return a + b
print(calculate_sum(5, 10))  # Output: 15

#function for table of a number
def print_table(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
print_table(5)  # Output: Table of 5

#function for factorial of a number
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
print(factorial(5))  # Output: 120

#empty function
def empty_function():
    print("hello_world")
print(empty_function())  # Output: None (because the function does not return anything)

#a function may have no parameteres and no return value
def greet():
    print("Hello, welcome to the function tutorial!")   
print(greet())  # Output: None (because the function does not return anything)

#funtion for avg three numbers
def avg_num(a,b,c):
    return(a+b+c)/3
print(avg_num(10,20,30))  # Output: 20.0
    