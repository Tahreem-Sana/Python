#default parameters

def cal_pro(a=2, b=1):
    return a * b

print(cal_pro())  # Output: 2
print(cal_pro(5))  # Output: 10 
print(cal_pro(5, 3))  # Output: 15

#non default parameters are assigned first and then default parameters are assigned. 
# If we assign default parameters first and then non default parameters, it will give an error.

