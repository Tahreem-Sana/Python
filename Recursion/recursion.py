#call itself repeadedly in recursion
#every work of loop can be done by recursion and vice versa

def show(n):
    print(n)        #there is no recursion in this function
show(5)  # Output: 5       

#for print(5 to 4)
def show(n):
    if n==0:
        return
    print(n)
    show(n-1)
show(5)  # Output: 5 4 3 2 1

#call stack is used to store the function calls in recursion
#call stack is like a glass of water, when we call a function it is stored in the stack and
#  when the function is completed it is removed from the stack  

#recursion through factorial
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)

print(factorial(5))  # Output: 120
