num = int(input("Enter a number: "))
i = num
c = 1
while c<=10:
    print(num,"*",c,"=",num*c)
    c+=1


#print the numbers of the following list
#[1,4,9,16,25,36,49,64,81,100]

numbers = [1,4,9,16,25,36,49,64,81,100]
idx = 0
while (idx<len(numbers)):
    print(numbers[idx])
    idx+=1

#find any number at index in tuple
numbers = (1,4,9,16,25,36,49,64,81,100)
c =49
idx = 0
while (idx<len(numbers)):
    if (numbers[idx]==c):
        print("The number is found at index",idx)
    else:
        print("The number is not found at index",idx, "Findinggggg...")
    idx+=1
    
