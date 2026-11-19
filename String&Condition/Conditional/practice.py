light = "Green"
if (light=="red"):
    print("Stop")
elif (light=="Yellow"):                                     #if always check but elif check when if wrong
    print("Ready")
elif (light=="Green"):
    print("Go")
else:
    print("Wrong input")


#WAP to check if a number is entered by the user is edd or even
num = 78
if(num%2 == 0):
    print("Even")
else:
    print("Odd")

#WAP to find the greatest of 3 numbers enetred by the user.
a = 10
b = 20
c  = 30

if (a>b and a>c):
    print("a is greatest")
elif (b>a and b>c):
    print("b is greatest")
else:
    print("c is greatest")         #c is greatest because a and b are less than c


#WAP to check if a number is a multiple of 7 or not
a= 21
if (a%7==0):
    print("Multiple of 7")
else:
    print("Not a multiple of 7")