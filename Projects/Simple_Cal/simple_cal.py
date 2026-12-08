#simple calculator that is used for add,sub,divison,multiply.
print("choose from the given options:")
print("1 for addition.")
print("2 for subtraction.")
print("3 for multiplicaton.")
print("4 for divison.")

option = int(input("Enter your choose according to your need:"))
result = 0

if (option in [1,2,3,4]):
    num1 = int(input("Enter first number :"))
    num2 = int(input("Enter second number :"))

    if(option == 1):
        result = num1 + num2
    elif(option == 2):
        result = num1 - num2
    elif(option == 3):
        result = num1*num2
    elif(option == 4):
        result = num1//num2
    else:
        print("invalid choice")
    
else:
    print("invalid choice,please choose from 1,2,3 and 4.")

print("the result of the operation is {}".format(result))