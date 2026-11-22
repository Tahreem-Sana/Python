#write a recursive function to calculate the sum of the first n natural numbers
def sum_natural(n):
    if n == 0:
        return 0
    else:
        return n + sum_natural(n-1)

print(sum_natural(5))  # Output: 15



#write a recursive function to print all the elements in a list .
def print_list(lst, index=0):
    if index >= len(lst):
        return
    print(lst[index])
    print_list(lst, index + 1)

my_list = [1, 2, 3, 4, 5]
print_list(my_list)  # Output: 1 2 3 4 5