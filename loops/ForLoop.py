#for loop is used to iterate over a sequence (like a list, tuple, string) or other iterable objects. It allows you to execute a block of code repeatedly for each item in the sequence.
list = [1,2,3,4,5]
for el in list:
    print(el)       # This will print each element in the list on a new line

#for string
ts = ["hn", "hn1", "hn2"]
for n in ts:
    print(n)        # This will print each string in the list on a new line

#You can also use the range() function to generate a sequence of numbers and iterate over it
#  with a for loop.

for i in range(5):
    print(i)  # This will print numbers from 0 to 4


#for loop is also work with a tuple
tup = (1, 2, 3, 4, 5)
for el in tup:
    print(el)       # This will print each element in the tuple on a new line
    