#set is defined by curly brackets and it is unordered collection of unique items
my_set = {1, 2, 3, 4, 5}
print(my_set)  #{1, 2, 3, 4, 5
my_set = {1, 2, 3, 4, 5, 5, 5}
print(my_set)  #{1, 2, 3, 4, 5} #duplicate values are not allowed in set
my_set = {1, 2, 3, 4, 5, "tS", True, 3.14}
print(my_set)  #{1, 2, 3, 4, 5, 'tS', True, 3.14} #set can contain different data types
print(type(my_set))  #<class 'set'>

