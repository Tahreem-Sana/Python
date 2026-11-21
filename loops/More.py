#for printing the even values from 1 to 100 values 
for i in range(2,100,2):
    print(i)  # This will print even numbers from 2 to 98

#for printing the odd values from 1 to 100 values
for i in range(1,100,2):
    print(i)  # This will print odd numbers from 1 to 99

#for print the value from 100 to 1
for i in range(100,0,-1):
    print(i)  # This will print numbers from 100 to 1


#for printing a table of the number that is input by the user
num = int(input("Enter a number to print its table: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)  # This will print the multiplication table of the input number

#pass statment is used as a placeholder in Python.
#  It is a null statement that does nothing when executed.
#  It is often used in situations where a statement is syntactically required but no action is
#  needed.

#for printing the sum of numbers
n = 7
total = 0
for i in range(1, n+1):
    total += i  # This will add each number from 1 to 7 to the total
print("The sum of numbers from 1 to 7 is:", total)  # This will print the total sum


#for printing the factorial of a number
num = 5
factorial = 1
for i in range(1, num + 1):
    factorial *= i  # This will multiply each number from 1 to 5 to the factorial
print("The factorial of", num, "is:", factorial)  # This will print the factorial of the input number

