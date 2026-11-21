#write a program to check if a list contains a palindrome of element.
list1 = [1,2,1]
list2 = [1,2,3]

copy_list1 = list1.copy()
copy_list1.reverse()
if copy_list1 == list1:
    print("List 1 is a palindrome.")
else:
    print("List 1 is not a palindrome.")

copy_list2 = list2.copy()
copy_list2.reverse()
if copy_list2 == list2:
    print("List 2 is a palindrome.")
else:
    print("List 2 is not a palindrome.")


#WAP to find how many times "A" grade is appeared in the tuple of grades.
grades = ("A", "B", "C", "A", "D", "A", "B")
count = grades.count("A")
print(count)

#store the valus in a lists and sort it
grades = ["A", "B", "C", "A", "D", "A", "B"]
grades.sort()
print(grades)





