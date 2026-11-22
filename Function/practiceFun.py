#WAF to print the length of a list.(list is the parameter)
def print_len(lst):
    print(len(lst))
my_list = [1, 2, 3, 4, 5]
print_len(my_list)  # Output: 5


#WAF to print the elements of a list in a single line (list is the parameter)
def print_elements(lst):
    for item in lst:
        print(item, end=" ")
    print()  # Print a newline at the end

my_list = [1, 2, 3, 4, 5]
print_elements(my_list)  # Output: 1 2 3 4 5


#WAF to find the factorial of a number (number is the parameter)
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(5))  # Output: 120

#or
def factor(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact
print(factor(5))  # Output: 120


#WAF to find the sum of all numbers in a list (list is the parameter)
def sum_of_list(lst):
    total = 0
    for num in lst:
        total += num
    return total

my_list = [1, 2, 3, 4, 5]
print(sum_of_list(my_list))  # Output: 15


#WAF to find the maximum number in a list (list is the parameter)
def max_in_list(lst):
    if not lst:
        return None  # Return None for an empty list
    max_num = lst[0]
    for num in lst:
        if num > max_num:
            max_num = num
    return max_num

my_list = [1, 2, 3, 4, 5]
print(max_in_list(my_list))  # Output: 5


#WAF to convert USD toINR (amount is the parameter)
def usd_to_inr(amount):
    conversion_rate = 82.0  # Example conversion rate
    return amount * conversion_rate

print(usd_to_inr(10))  # Output: 820.0

#WAF to input number and function btayy even h k odd h (number is the parameter)
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even_odd(5))  # Output: Odd
print(check_even_odd(4))  # Output: Even