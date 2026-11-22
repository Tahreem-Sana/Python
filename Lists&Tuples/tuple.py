#tuple is a collection which is ordered and unchangeable. 
# In Python tuples are written with round brackets.
#tuples are immutable, meaning that you cannot change, add, or remove items after the tuple has been created.

tup = (1, 2, 3, 4, 5)

print(tup)          #(1, 2, 3, 4, 5)
print(tup[0])       #1
print(tup[1:4])     #(2, 3, 4)

tup1 = (1)      #This is not a tuple, it's an integer
print(type(tup1))     #<class 'int'>

tup2 = (1,)     #This is a tuple with one element
print(type(tup2))     #<class 'tuple'>

