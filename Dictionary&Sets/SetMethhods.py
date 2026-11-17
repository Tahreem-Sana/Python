#sets element immutable but set itself is mutable

students = set()
students.add("Alice")
students.add("Bob")
students.add(18)
print(students)  #{'Alice', 'Bob', 18}

students.pop()
print(students)  #{'Bob', 18} #it removes and returns an arbitrary element from the set. If the set is empty, raises a KeyError.

students.remove("Alice")
print(students)  #{'Bob', 18}
print(len(students))  #2

students.clear()
print(students)  #set() #empty set
print(len(students))  #0

#set.union() method returns a new set that contains all the elements from both sets, without duplicates.
#set.intersection() method returns a new set that contains only the elements that are present in both sets.

