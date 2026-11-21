list = [1, 2, 4, 5,3]
print(list.append(6))     #append the asssigned value to the end of the list
print(list)            #[1, 2, 4, 5, 3, 6]
list.sort()         #sorts the list in ascending order
print(list)            #[1, 2, 3, 4, 5, 6]
list.reverse()      #reverses the list
print(list)            #[6, 5, 4, 3, 2, 1]
list.insert(2, 10)     #inserts the value at the specified index
print(list)            #[6, 5, 10, 4, 3, 2, 1]
list.remove(10)       #removes the first occurrence of the specified value
print(list)            #[6, 5, 4, 3, 2, 1]
list.pop(2)          #removes and returns the item at the specified index
print(list)            #[6, 5, 3, 2, 1]

#New in a,b,c
new = ['b','c','a','f','e','d']
new.sort(reverse=True)     #sorts the list in descending order
print(new)             #['f', 'e', 'd', 'c', 'b', 'a']



