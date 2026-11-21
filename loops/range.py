#range is defined as a built-in function in Python that generates a sequence of numbers.
#  It is commonly used in for loops to specify the number of iterations or to create a sequence 
# of numbers to iterate over.

b = range(5)  # This will create a range object that generates numbers from 0 to 4
for i in b:
    print(i)  # This will print numbers from 0 to 4

# another example of range for same process (directly in for loop)

for i in range(5):
    print(i)  # This will also print numbers from 0 to 4

#another one with start and end values
for i in range(1, 6):
    print(i)  # This will print numbers from 1 to 5

# you can also specify a step value in the range function
for i in range(0, 10, 2):
    print(i)  # This will print even numbers from 0 to 8

